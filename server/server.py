from concurrent import futures
import grpc
import student_pb2
import student_pb2_grpc

STUDENTS = {1: {"id": 1, "name": "Ali", "course": "Computer Science"}, 2: {"id": 2, "name": "Sara", "course": "Software Engineering"}}

class StudentService(student_pb2_grpc.StudentServiceServicer):
    def GetStudent(self, request, context):
        student = STUDENTS.get(request.student_id)
        if not student:
            context.set_code(grpc.StatusCode.NOT_FOUND)
            context.set_details("Student not found")
            return student_pb2.Student()
        return student_pb2.Student(id=student["id"], name=student["name"], course=student["course"])

def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    student_pb2_grpc.add_StudentServiceServicer_to_server(StudentService(), server)
    server.add_insecure_port("[::]:50051")
    server.start()
    print("gRPC server running on port 50051")
    server.wait_for_termination()

if __name__ == "__main__":
    serve()
