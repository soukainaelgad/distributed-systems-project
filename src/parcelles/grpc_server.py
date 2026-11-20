from concurrent import futures

import grpc

import parcelles_pb2
import parcelles_pb2_grpc
from main import SessionLocal, ParcelleDB


class ParcelleService(parcelles_pb2_grpc.ParcelleServiceServicer):
    def GetSeuils(self, request, context):
        with SessionLocal() as db:
            row = db.get(ParcelleDB, request.parcelle_id)
            if not row:
                context.abort(grpc.StatusCode.NOT_FOUND, "Parcelle introuvable")
            return parcelles_pb2.SeuilsResponse(
                parcelle_id=row.id,
                humidite_sol_min=row.humidite_sol_min,
                humidite_sol_max=row.humidite_sol_max,
                temperature_min=row.temperature_min,
                temperature_max=row.temperature_max,
                humidite_air_min=row.humidite_air_min,
                humidite_air_max=row.humidite_air_max,
            )


def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    parcelles_pb2_grpc.add_ParcelleServiceServicer_to_server(ParcelleService(), server)
    server.add_insecure_port("[::]:50051")
    server.start()
    print("Serveur gRPC démarré sur le port 50051")
    server.wait_for_termination()


if __name__ == "__main__":
    serve()