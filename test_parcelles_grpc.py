import os
import sys
import grpc

sys.path.insert(0, os.path.join("src", "parcelles"))

import parcelles_pb2
import parcelles_pb2_grpc

address = os.getenv("PARCELLES_GRPC_ADDRESS")

print("Adresse du service :", address)

try:
    with grpc.insecure_channel(address) as channel:
        grpc.channel_ready_future(channel).result(timeout=5)

        stub = parcelles_pb2_grpc.ParcelleServiceStub(channel)

        request = parcelles_pb2.SeuilsRequest(
            parcelle_id="P1"
        )

        response = stub.GetSeuils(request, timeout=5)

        print("Connexion gRPC réussie !")
        print("Réponse reçue :")
        print(response)

except grpc.FutureTimeoutError:
    print("Le serveur gRPC ne répond pas à cette adresse.")

except grpc.RpcError as e:
    print("Erreur gRPC :", e)