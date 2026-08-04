# Simple gRPC API

A beginner-friendly Python gRPC API demonstrating one client-server operation: `GetStudent`.

## Technologies
- Python
- gRPC
- Protocol Buffers

## Structure
```text
grpc-api/
├── server/
│   ├── server.py
│   └── student.proto
├── client/
│   └── client.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation
```bash
pip install -r requirements.txt
```

## Generate gRPC files
From the project root:
```bash
python -m grpc_tools.protoc -I server --python_out=server --grpc_python_out=server server/student.proto
```

## Run server
```bash
python server/server.py
```
Expected:
```text
gRPC server running on port 50051
```

## Run client
In a second terminal:
```bash
python client/client.py
```
Enter `1` for:
```text
Student ID: 1
Name: Ali
Course: Computer Science
```
Try `99` to see a `NOT_FOUND` gRPC error.

## Flow
```text
Python Client → gRPC Request → gRPC Server → In-memory Data → gRPC Response → Client
```
