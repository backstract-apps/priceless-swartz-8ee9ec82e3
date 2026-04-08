

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-778ca399a08447bab3831babb94b86f2-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzU2NzAxMDEsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ2ZTJmLTZkMDEtN2Q5OC1iOWI5LTc2MTJhZWE3ZGI3YyJdfSwicnciOnsibnMiOlsiMDE5ZDZlMmYtNmQwMS03ZDk4LWI5YjktNzYxMmFlYTdkYjdjIl19fSwicmlkIjoiNTYxNjUxMTQtMjQ5OC00NThkLTgzNzEtMjc4YTEyMmNkODdiIn0.zqkXlhCeBCcrpglhYJgLTWwA_IgfMSKibOpEri-4d-vfIw39nEHVplIB7_Z9vwvUZgUf72d7tO-a9ip8pmzkCw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

