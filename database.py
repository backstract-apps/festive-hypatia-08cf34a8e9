

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-f6e0783045a840e0974da2941cc5f99c-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3ODE0Mzg3MDIsInAiOnsicm9hIjp7Im5zIjpbIjAxOWVjNjA1LTU5MDEtNzc1OS1hOWNjLWIzZmQ3ODNkM2Q1ZSJdfSwicnciOnsibnMiOlsiMDE5ZWM2MDUtNTkwMS03NzU5LWE5Y2MtYjNmZDc4M2QzZDVlIl19fSwicmlkIjoiZDBmMjI5YWQtMjBmMS00ZWE1LWE1ZTctYmNlZGNjYmUxMWQ1In0.EYQIpFklChnZOtidc87l_l8vBaGUWG1-6fszOc6VTtyhtb2948WiQUkvJMnHUEUXdJflirj_6tMxryeBeuZsDg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

