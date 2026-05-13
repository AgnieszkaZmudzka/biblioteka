from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
##jak nie rozpoznaje importów modułów tzn że interpreter nie używa venva

engine = create_engine("sqlite:///database.db")
SessionLocal = sessionmaker(bind = engine)
Base = declarative_base()



