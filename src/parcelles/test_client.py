import grpc

import parcelles_pb2
import parcelles_pb2_grpc

with grpc.insecure_channel("localhost:50051") as channel:
    stub = parcelles_pb2_grpc.ParcelleServiceStub(channel)
    reponse = stub.GetSeuils(parcelles_pb2.SeuilsRequest(parcelle_id="P1"))
    print(reponse)