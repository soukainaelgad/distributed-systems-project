import os
import sys
from pathlib import Path

import grpc

# Locate the generated gRPC files inside src/parcelles
PARCELLES_DIR = Path(__file__).resolve().parent.parent / "parcelles"

if str(PARCELLES_DIR) not in sys.path:
    sys.path.insert(0, str(PARCELLES_DIR))

import parcelles_pb2
import parcelles_pb2_grpc


# Khadija's gRPC server address
GRPC_ADDRESS = os.getenv(
    "PARCELLES_GRPC_ADDRESS",
    "100.88.166.0:50051"
)


def get_seuils(parcelle_id):
    """
    Retrieve the six thresholds for a parcel
    from the Parcelles gRPC service.
    """

    with grpc.insecure_channel(GRPC_ADDRESS) as channel:

        stub = parcelles_pb2_grpc.ParcelleServiceStub(channel)

        request = parcelles_pb2.SeuilsRequest(
            parcelle_id=parcelle_id
        )

        response = stub.GetSeuils(
            request,
            timeout=5
        )

        return {
            "parcelle_id": response.parcelle_id,
            "humidite_sol_min": response.humidite_sol_min,
            "humidite_sol_max": response.humidite_sol_max,
            "temperature_min": response.temperature_min,
            "temperature_max": response.temperature_max,
            "humidite_air_min": response.humidite_air_min,
            "humidite_air_max": response.humidite_air_max
        }


if __name__ == "__main__":

    try:

        seuils = get_seuils("P1")

        print("Thresholds received successfully:")
        print(seuils)

    except grpc.RpcError as error:

        print("gRPC request failed.")
        print("Status:", error.code())
        print("Details:", error.details())