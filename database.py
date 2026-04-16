

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-d1bbf664997845698b2bb0f7183e99c6-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzYzNDE5NzUsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ5NjNiLTY5MDEtNzJlMy1iM2RkLTdkYmNmNjJjZTBhZiJdfSwicnciOnsibnMiOlsiMDE5ZDk2M2ItNjkwMS03MmUzLWIzZGQtN2RiY2Y2MmNlMGFmIl19fSwicmlkIjoiNDEwY2YxMjItNGNkNC00YTk4LWI5Y2ItODVlOTc3ZTQxOTk1In0.hiqUQSom_seyzNsN8hWhNPuhSBwF60rZY0vC29OjXnSgzko3e53JYgFvaobUzLGUdUmSDTNM3OH-60mXsWcqAw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

