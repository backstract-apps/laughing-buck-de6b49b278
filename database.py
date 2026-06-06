

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-90c044a0b0ab498498fca3c87357ba1e-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3ODA3MjEwMjIsInAiOnsicm9hIjp7Im5zIjpbIjAxOWU5YjNlLTZkMDEtN2RkNS04ZmFmLTMzODRiZWJkMGMwYyJdfSwicnciOnsibnMiOlsiMDE5ZTliM2UtNmQwMS03ZGQ1LThmYWYtMzM4NGJlYmQwYzBjIl19fSwicmlkIjoiYTg3ZTgzODUtMzM0Zi00YWE4LWI2M2UtMDdhMWNjZDcyNDJhIn0.XUd4E-6lPmcnGG5QrN_32mGOvwRdKVEfVswIHS2n2055AM3nAG1uo_yxXZpvvFJNwNdL36q7OK2T5UPaGHUnDw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

