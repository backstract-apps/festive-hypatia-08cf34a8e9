from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text as text_sql, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class DriverLocations(Base):
    __tablename__ = "driver_locations"

    id = Column(Integer, primary_key=True, autoincrement=True)
    profile_id = Column(Integer)
    lat = Column(Float)
    lng = Column(Float)
    heading = Column(Float, nullable=True)
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class DriverVehicles(Base):
    __tablename__ = "driver_vehicles"

    id = Column(Integer, primary_key=True, autoincrement=True)
    profile_id = Column(Integer)
    vehicle_category_id = Column(Integer)
    make = Column(String)
    model = Column(String)
    year = Column(Integer)
    license_plate = Column(String)
    color = Column(String, nullable=True)
    is_verified = Column(Integer)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class EmergencyContacts(Base):
    __tablename__ = "emergency_contacts"

    id = Column(Integer, primary_key=True, autoincrement=True)
    profile_id = Column(Integer)
    contact_name = Column(String)
    contact_phone = Column(String)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class FareNegotiations(Base):
    __tablename__ = "fare_negotiations"

    id = Column(Integer, primary_key=True, autoincrement=True)
    ride_id = Column(Integer)
    offered_by_profile_id = Column(Integer)
    offer_amount = Column(Float)
    note = Column(String, nullable=True)
    status = Column(String)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class OtpVerifications(Base):
    __tablename__ = "otp_verifications"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer)
    phone_number = Column(String)
    otp_code = Column(String)
    is_used = Column(Integer)
    expires_at_dt = Column(DateTime, server_default=text_sql("now()"))
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class Payments(Base):
    __tablename__ = "payments"

    id = Column(Integer, primary_key=True, autoincrement=True)
    ride_id = Column(Integer)
    payer_profile_id = Column(Integer)
    amount = Column(Float)
    method = Column(String)
    status = Column(String)
    promo_code_used = Column(String, nullable=True)
    cashback_applied = Column(Float, nullable=True)
    transaction_ref = Column(String, nullable=True)
    receipt_url = Column(String, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class Profiles(Base):
    __tablename__ = "profiles"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer)
    full_name = Column(String)
    phone_number = Column(String)
    profile_photo_url = Column(String, nullable=True)
    wallet_balance = Column(Float)
    referral_code = Column(String, nullable=True)
    is_online = Column(Integer)
    avg_rating = Column(Float, nullable=True)
    total_rides = Column(Integer)
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class PromoCodes(Base):
    __tablename__ = "promo_codes"

    id = Column(Integer, primary_key=True, autoincrement=True)
    code = Column(String)
    discount_type = Column(String)
    discount_value = Column(Float)
    max_discount_cap = Column(Float, nullable=True)
    min_fare_required = Column(Float, nullable=True)
    usage_limit = Column(Integer, nullable=True)
    usage_count = Column(Integer)
    valid_from_dt = Column(DateTime, server_default=text_sql("now()"))
    valid_until_dt = Column(DateTime, server_default=text_sql("now()"))
    is_active = Column(Integer)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class Ratings(Base):
    __tablename__ = "ratings"

    id = Column(Integer, primary_key=True, autoincrement=True)
    ride_id = Column(Integer)
    rated_by_user_id = Column(Integer)
    rated_user_id = Column(Integer)
    score = Column(Integer)
    tags = Column(String, nullable=True)
    comment = Column(String, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class Referrals(Base):
    __tablename__ = "referrals"

    id = Column(Integer, primary_key=True, autoincrement=True)
    referrer_profile_id = Column(Integer)
    referred_profile_id = Column(Integer)
    bonus_credited = Column(Float)
    is_bonus_paid = Column(Integer)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class Rides(Base):
    __tablename__ = "rides"

    id = Column(Integer, primary_key=True, autoincrement=True)
    rider_id = Column(Integer)
    driver_id = Column(Integer, nullable=True)
    vehicle_category_id = Column(Integer, nullable=True)
    pickup_lat = Column(Float)
    pickup_lng = Column(Float)
    pickup_address = Column(String)
    drop_lat = Column(Float)
    drop_lng = Column(Float)
    drop_address = Column(String)
    vehicle_type = Column(String)
    fare_offered = Column(Float, nullable=True)
    fare_final = Column(Float, nullable=True)
    fare_mode = Column(String)
    estimated_distance_km = Column(Float, nullable=True)
    estimated_duration_min = Column(Integer, nullable=True)
    surge_multiplier = Column(Float, nullable=True)
    status = Column(String)
    otp = Column(String, nullable=True)
    is_sos_triggered = Column(Integer)
    live_share_token = Column(String, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    accepted_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    started_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    completed_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    cancelled_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class SavedLocations(Base):
    __tablename__ = "saved_locations"

    id = Column(Integer, primary_key=True, autoincrement=True)
    profile_id = Column(Integer)
    label = Column(String)
    address = Column(String)
    lat = Column(Float)
    lng = Column(Float)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class SosEvents(Base):
    __tablename__ = "sos_events"

    id = Column(Integer, primary_key=True, autoincrement=True)
    ride_id = Column(Integer)
    triggered_by_profile_id = Column(Integer)
    lat = Column(Float, nullable=True)
    lng = Column(Float, nullable=True)
    contacts_notified = Column(Integer)
    is_resolved = Column(Integer)
    support_notified_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    resolved_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class SurgeZones(Base):
    __tablename__ = "surge_zones"

    id = Column(Integer, primary_key=True, autoincrement=True)
    zone_name = Column(String)
    center_lat = Column(Float)
    center_lng = Column(Float)
    radius_km = Column(Float)
    multiplier = Column(Float)
    is_active = Column(Integer)
    valid_from_dt = Column(DateTime, server_default=text_sql("now()"))
    valid_until_dt = Column(DateTime, server_default=text_sql("now()"))
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class Users(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, autoincrement=True)
    email = Column(String)
    password = Column(String)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class VehicleCategories(Base):
    __tablename__ = "vehicle_categories"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String)
    description = Column(String, nullable=True)
    base_fare = Column(Float)
    per_km_rate = Column(Float)
    per_min_rate = Column(Float)
    carbon_footprint_grams_per_km = Column(Float, nullable=True)
    icon_url = Column(String, nullable=True)
    is_active = Column(Integer)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class WalletTransactions(Base):
    __tablename__ = "wallet_transactions"

    id = Column(Integer, primary_key=True, autoincrement=True)
    profile_id = Column(Integer)
    amount = Column(Float)
    transaction_type = Column(String)
    reference_id = Column(Integer, nullable=True)
    description = Column(String, nullable=True)
    balance_after = Column(Float)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


