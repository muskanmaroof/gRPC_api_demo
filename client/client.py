import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "server"))
import grpc
import student_pb2
import student_pb2_grpc

with grpc.insecure_channel("localhost:50051") as channel:
    stub = student_pb2_grpc.StudentServiceStub(channel)
    student_id = int(input("Enter student ID: "))
    try:
        response = stub.GetStudent(student_pb2.StudentRequest(student_id=student_id))
        print("Student ID:", response.id)
        print("Name:", response.name)
        print("Course:", response.course)
    except grpc.RpcError as error:
        print("Error:", error.code().name)
        print(error.details())
