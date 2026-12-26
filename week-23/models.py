from sqlalchemy.orm import Mapped, mapped_column
from database import Base

class Company(Base):
    __tablename__ = "companies"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    city: Mapped[str]
    revenue: Mapped[float]
    sector: Mapped[str | None]

