import uuid
from sqlalchemy import Column, String, Integer, Float, Text, Enum, ForeignKey, Table
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from app.infrastructure.databases.base import Base
from app.domain.shared.enums import RoomStatus


room_amenities = Table(
    "room_amenities",
    Base.metadata,
    Column("room_id", UUID(as_uuid=True), ForeignKey("rooms.id"), primary_key=True),
    Column("amenity_id", UUID(as_uuid=True), ForeignKey("amenities.id"), primary_key=True),
)


class RoomType(Base):
    __tablename__ = "room_types"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    hotel_id = Column(UUID(as_uuid=True), ForeignKey("hotels.id"), nullable=False)
    name = Column(String(150), nullable=False)
    description = Column(Text, nullable=True)
    capacity = Column(Integer, nullable=False)
    base_price = Column(Float, nullable=False)

    rooms = relationship("Room", back_populates="room_type")


class Amenity(Base):
    __tablename__ = "amenities"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String(150), nullable=False, unique=True)
    icon = Column(String(150), nullable=True)

    rooms = relationship("Room", secondary=room_amenities, back_populates="amenities")


class Room(Base):
    __tablename__ = "rooms"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    hotel_id = Column(UUID(as_uuid=True), ForeignKey("hotels.id"), nullable=False)
    room_type_id = Column(UUID(as_uuid=True), ForeignKey("room_types.id"), nullable=False)
    room_number = Column(String(50), nullable=False)
    floor = Column(Integer, nullable=False)
    status = Column(Enum(RoomStatus, name="room_status", native_enum=False), nullable=False, default=RoomStatus.AVAILABLE)

    room_type = relationship("RoomType", back_populates="rooms")
    amenities = relationship("Amenity", secondary=room_amenities, back_populates="rooms")
