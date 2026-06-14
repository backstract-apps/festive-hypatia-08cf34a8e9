from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from loguru import logger
from fastapi import Request, UploadFile, HTTPException, status
from fastapi.responses import RedirectResponse, StreamingResponse
import models, schemas
import boto3
import jwt
from datetime import datetime, timezone, date, time
import requests
import math
import os
import json
import random
import asyncio
from pathlib import Path
from dotenv import load_dotenv
from agents import (
    Agent,
    Runner,
    RunConfig,
    ModelSettings,
    InputGuardrail,
    OutputGuardrail,
)
import agent_session_store as store


load_dotenv()


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


class SessionStoreAdapter:

    def load_session(self, session_id: str) -> dict:
        return store.load_session_memory(session_id)

    def save_session(self, session_id: str, data: dict) -> None:
        store.save_session_memory(session_id, data)


_memory_adapter = SessionStoreAdapter()


async def agent_create_session(body: str):
    """Start a new chat session."""
    meta = store.create_session(title=body, session_id=body)
    return meta


async def agent_get_history(session_id: str):
    """Return the human-readable message history for a session."""
    if not store.get_session(session_id):
        raise HTTPException(404, "Session not found")
    messages = store.get_chat_history(session_id)
    return {"session_id": session_id, "messages": messages}


async def _agent_generate_title(
    first_message: str, run_config: RunConfig, agent: Agent
) -> str:
    """Ask the LLM for a short 4-word session title from the first user message."""
    try:
        result = await asyncio.wait_for(
            Runner.run(
                agent,
                f"Give a 4-word title (no quotes, no punctuation) that summarises this message: {first_message[:300]}",
                run_config=run_config,
            ),
            timeout=15,
        )
        title = str(result.final_output).strip()[:60]
        return title if title else first_message[:40]
    except Exception:
        return first_message[:40]


async def get_profiles(
    request: Request,
    db: Session,
):

    query = db.query(models.Profiles)

    profiles_all = query.all()
    profiles_all = (
        [new_data.to_dict() for new_data in profiles_all]
        if profiles_all
        else profiles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_all": profiles_all},
    }
    return res


async def get_driver_vehicles(
    request: Request,
    db: Session,
):

    query = db.query(models.DriverVehicles)

    driver_vehicles_all = query.all()
    driver_vehicles_all = (
        [new_data.to_dict() for new_data in driver_vehicles_all]
        if driver_vehicles_all
        else driver_vehicles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"driver_vehicles_all": driver_vehicles_all},
    }
    return res


async def get_referrals(
    request: Request,
    db: Session,
):

    query = db.query(models.Referrals)

    referrals_all = query.all()
    referrals_all = (
        [new_data.to_dict() for new_data in referrals_all]
        if referrals_all
        else referrals_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"referrals_all": referrals_all},
    }
    return res


async def get_promo_codes(
    request: Request,
    db: Session,
):

    query = db.query(models.PromoCodes)

    promo_codes_all = query.all()
    promo_codes_all = (
        [new_data.to_dict() for new_data in promo_codes_all]
        if promo_codes_all
        else promo_codes_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"promo_codes_all": promo_codes_all},
    }
    return res


async def get_rides(
    request: Request,
    db: Session,
):

    query = db.query(models.Rides)

    rides_all = query.all()
    rides_all = (
        [new_data.to_dict() for new_data in rides_all] if rides_all else rides_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rides_all": rides_all},
    }
    return res


async def get_rides_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Rides)
    query = query.filter(and_(models.Rides.id == id))

    rides_one = query.first()

    rides_one = (
        (rides_one.to_dict() if hasattr(rides_one, "to_dict") else vars(rides_one))
        if rides_one
        else rides_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rides_one": rides_one},
    }
    return res


async def get_otp_verifications(
    request: Request,
    db: Session,
):

    query = db.query(models.OtpVerifications)

    otp_verifications_all = query.all()
    otp_verifications_all = (
        [new_data.to_dict() for new_data in otp_verifications_all]
        if otp_verifications_all
        else otp_verifications_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"otp_verifications_all": otp_verifications_all},
    }
    return res


async def get_otp_verifications_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.OtpVerifications)
    query = query.filter(and_(models.OtpVerifications.id == id))

    otp_verifications_one = query.first()

    otp_verifications_one = (
        (
            otp_verifications_one.to_dict()
            if hasattr(otp_verifications_one, "to_dict")
            else vars(otp_verifications_one)
        )
        if otp_verifications_one
        else otp_verifications_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"otp_verifications_one": otp_verifications_one},
    }
    return res


async def get_users(
    request: Request,
    db: Session,
):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def post_rides(
    request: Request,
    db: Session,
    raw_data: schemas.PostRides,
):
    rider_id: Union[int, float] = raw_data.rider_id
    driver_id: Union[int, float] = raw_data.driver_id
    vehicle_category_id: Union[int, float] = raw_data.vehicle_category_id
    pickup_lat: float = raw_data.pickup_lat
    pickup_lng: float = raw_data.pickup_lng
    pickup_address: str = raw_data.pickup_address
    drop_lat: float = raw_data.drop_lat
    drop_lng: float = raw_data.drop_lng
    drop_address: str = raw_data.drop_address
    vehicle_type: str = raw_data.vehicle_type
    fare_offered: float = raw_data.fare_offered
    fare_final: float = raw_data.fare_final
    fare_mode: str = raw_data.fare_mode
    estimated_distance_km: float = raw_data.estimated_distance_km
    estimated_duration_min: Union[int, float] = raw_data.estimated_duration_min
    surge_multiplier: float = raw_data.surge_multiplier
    status: str = raw_data.status
    otp: str = raw_data.otp
    is_sos_triggered: Union[int, float] = raw_data.is_sos_triggered
    live_share_token: str = raw_data.live_share_token
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    accepted_at_dt: str = convert_to_datetime(raw_data.accepted_at_dt)
    started_at_dt: str = convert_to_datetime(raw_data.started_at_dt)
    completed_at_dt: str = convert_to_datetime(raw_data.completed_at_dt)
    cancelled_at_dt: str = convert_to_datetime(raw_data.cancelled_at_dt)

    record_to_be_added = {
        "otp": otp,
        "status": status,
        "drop_lat": drop_lat,
        "drop_lng": drop_lng,
        "rider_id": rider_id,
        "driver_id": driver_id,
        "fare_mode": fare_mode,
        "fare_final": fare_final,
        "pickup_lat": pickup_lat,
        "pickup_lng": pickup_lng,
        "drop_address": drop_address,
        "fare_offered": fare_offered,
        "vehicle_type": vehicle_type,
        "created_at_dt": created_at_dt,
        "started_at_dt": started_at_dt,
        "accepted_at_dt": accepted_at_dt,
        "pickup_address": pickup_address,
        "cancelled_at_dt": cancelled_at_dt,
        "completed_at_dt": completed_at_dt,
        "is_sos_triggered": is_sos_triggered,
        "live_share_token": live_share_token,
        "surge_multiplier": surge_multiplier,
        "vehicle_category_id": vehicle_category_id,
        "estimated_distance_km": estimated_distance_km,
        "estimated_duration_min": estimated_duration_min,
    }
    new_rides = models.Rides(**record_to_be_added)
    db.add(new_rides)
    db.commit()
    db.refresh(new_rides)
    rides_inserted_record = new_rides.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rides_inserted_record": rides_inserted_record},
    }
    return res


async def post_otp_verifications(
    request: Request,
    db: Session,
    raw_data: schemas.PostOtpVerifications,
):
    user_id: Union[int, float] = raw_data.user_id
    phone_number: str = raw_data.phone_number
    otp_code: str = raw_data.otp_code
    is_used: Union[int, float] = raw_data.is_used
    expires_at_dt: str = convert_to_datetime(raw_data.expires_at_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "is_used": is_used,
        "user_id": user_id,
        "otp_code": otp_code,
        "phone_number": phone_number,
        "created_at_dt": created_at_dt,
        "expires_at_dt": expires_at_dt,
    }
    new_otp_verifications = models.OtpVerifications(**record_to_be_added)
    db.add(new_otp_verifications)
    db.commit()
    db.refresh(new_otp_verifications)
    otp_verifications_inserted_record = new_otp_verifications.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "otp_verifications_inserted_record": otp_verifications_inserted_record
        },
    }
    return res


async def get_emergency_contacts(
    request: Request,
    db: Session,
):

    query = db.query(models.EmergencyContacts)

    emergency_contacts_all = query.all()
    emergency_contacts_all = (
        [new_data.to_dict() for new_data in emergency_contacts_all]
        if emergency_contacts_all
        else emergency_contacts_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"emergency_contacts_all": emergency_contacts_all},
    }
    return res


async def get_surge_zones(
    request: Request,
    db: Session,
):

    query = db.query(models.SurgeZones)

    surge_zones_all = query.all()
    surge_zones_all = (
        [new_data.to_dict() for new_data in surge_zones_all]
        if surge_zones_all
        else surge_zones_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"surge_zones_all": surge_zones_all},
    }
    return res


async def get_saved_locations(
    request: Request,
    db: Session,
):

    query = db.query(models.SavedLocations)

    saved_locations_all = query.all()
    saved_locations_all = (
        [new_data.to_dict() for new_data in saved_locations_all]
        if saved_locations_all
        else saved_locations_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"saved_locations_all": saved_locations_all},
    }
    return res


async def get_fare_negotiations(
    request: Request,
    db: Session,
):

    query = db.query(models.FareNegotiations)

    fare_negotiations_all = query.all()
    fare_negotiations_all = (
        [new_data.to_dict() for new_data in fare_negotiations_all]
        if fare_negotiations_all
        else fare_negotiations_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"fare_negotiations_all": fare_negotiations_all},
    }
    return res


async def get_sos_events(
    request: Request,
    db: Session,
):

    query = db.query(models.SosEvents)

    sos_events_all = query.all()
    sos_events_all = (
        [new_data.to_dict() for new_data in sos_events_all]
        if sos_events_all
        else sos_events_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"sos_events_all": sos_events_all},
    }
    return res


async def get_sos_events_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.SosEvents)
    query = query.filter(and_(models.SosEvents.id == id))

    sos_events_one = query.first()

    sos_events_one = (
        (
            sos_events_one.to_dict()
            if hasattr(sos_events_one, "to_dict")
            else vars(sos_events_one)
        )
        if sos_events_one
        else sos_events_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"sos_events_one": sos_events_one},
    }
    return res


async def post_sos_events(
    request: Request,
    db: Session,
    raw_data: schemas.PostSosEvents,
):
    ride_id: Union[int, float] = raw_data.ride_id
    triggered_by_profile_id: Union[int, float] = raw_data.triggered_by_profile_id
    lat: float = raw_data.lat
    lng: float = raw_data.lng
    contacts_notified: Union[int, float] = raw_data.contacts_notified
    is_resolved: Union[int, float] = raw_data.is_resolved
    support_notified_at_dt: str = convert_to_datetime(raw_data.support_notified_at_dt)
    resolved_at_dt: str = convert_to_datetime(raw_data.resolved_at_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "lat": lat,
        "lng": lng,
        "ride_id": ride_id,
        "is_resolved": is_resolved,
        "created_at_dt": created_at_dt,
        "resolved_at_dt": resolved_at_dt,
        "contacts_notified": contacts_notified,
        "support_notified_at_dt": support_notified_at_dt,
        "triggered_by_profile_id": triggered_by_profile_id,
    }
    new_sos_events = models.SosEvents(**record_to_be_added)
    db.add(new_sos_events)
    db.commit()
    db.refresh(new_sos_events)
    sos_events_inserted_record = new_sos_events.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"sos_events_inserted_record": sos_events_inserted_record},
    }
    return res


async def put_sos_events_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutSosEventsId,
):
    id: str = raw_data.id
    ride_id: Union[int, float] = raw_data.ride_id
    triggered_by_profile_id: Union[int, float] = raw_data.triggered_by_profile_id
    lat: float = raw_data.lat
    lng: float = raw_data.lng
    contacts_notified: Union[int, float] = raw_data.contacts_notified
    is_resolved: Union[int, float] = raw_data.is_resolved
    support_notified_at_dt: str = convert_to_datetime(raw_data.support_notified_at_dt)
    resolved_at_dt: str = convert_to_datetime(raw_data.resolved_at_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.SosEvents)
    query = query.filter(and_(models.SosEvents.id == id))
    sos_events_edited_record = query.first()

    if sos_events_edited_record:
        for key, value in {
            "id": id,
            "lat": lat,
            "lng": lng,
            "ride_id": ride_id,
            "is_resolved": is_resolved,
            "created_at_dt": created_at_dt,
            "resolved_at_dt": resolved_at_dt,
            "contacts_notified": contacts_notified,
            "support_notified_at_dt": support_notified_at_dt,
            "triggered_by_profile_id": triggered_by_profile_id,
        }.items():
            setattr(sos_events_edited_record, key, value)

        db.commit()

        db.refresh(sos_events_edited_record)

        sos_events_edited_record = (
            sos_events_edited_record.to_dict()
            if hasattr(sos_events_edited_record, "to_dict")
            else vars(sos_events_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"sos_events_edited_record": sos_events_edited_record},
    }
    return res


async def delete_sos_events_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.SosEvents)
    query = query.filter(and_(models.SosEvents.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        sos_events_deleted = record_to_delete.to_dict()
    else:
        sos_events_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"sos_events_deleted": sos_events_deleted},
    }
    return res


async def get_ratings(
    request: Request,
    db: Session,
):

    query = db.query(models.Ratings)

    ratings_all = query.all()
    ratings_all = (
        [new_data.to_dict() for new_data in ratings_all] if ratings_all else ratings_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ratings_all": ratings_all},
    }
    return res


async def get_ratings_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Ratings)
    query = query.filter(and_(models.Ratings.id == id))

    ratings_one = query.first()

    ratings_one = (
        (
            ratings_one.to_dict()
            if hasattr(ratings_one, "to_dict")
            else vars(ratings_one)
        )
        if ratings_one
        else ratings_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ratings_one": ratings_one},
    }
    return res


async def post_ratings(
    request: Request,
    db: Session,
    raw_data: schemas.PostRatings,
):
    ride_id: Union[int, float] = raw_data.ride_id
    rated_by_user_id: Union[int, float] = raw_data.rated_by_user_id
    rated_user_id: Union[int, float] = raw_data.rated_user_id
    score: Union[int, float] = raw_data.score
    tags: str = raw_data.tags
    comment: str = raw_data.comment
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "tags": tags,
        "score": score,
        "comment": comment,
        "ride_id": ride_id,
        "created_at_dt": created_at_dt,
        "rated_user_id": rated_user_id,
        "rated_by_user_id": rated_by_user_id,
    }
    new_ratings = models.Ratings(**record_to_be_added)
    db.add(new_ratings)
    db.commit()
    db.refresh(new_ratings)
    ratings_inserted_record = new_ratings.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ratings_inserted_record": ratings_inserted_record},
    }
    return res


async def put_ratings_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutRatingsId,
):
    id: str = raw_data.id
    ride_id: Union[int, float] = raw_data.ride_id
    rated_by_user_id: Union[int, float] = raw_data.rated_by_user_id
    rated_user_id: Union[int, float] = raw_data.rated_user_id
    score: Union[int, float] = raw_data.score
    tags: str = raw_data.tags
    comment: str = raw_data.comment
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Ratings)
    query = query.filter(and_(models.Ratings.id == id))
    ratings_edited_record = query.first()

    if ratings_edited_record:
        for key, value in {
            "id": id,
            "tags": tags,
            "score": score,
            "comment": comment,
            "ride_id": ride_id,
            "created_at_dt": created_at_dt,
            "rated_user_id": rated_user_id,
            "rated_by_user_id": rated_by_user_id,
        }.items():
            setattr(ratings_edited_record, key, value)

        db.commit()

        db.refresh(ratings_edited_record)

        ratings_edited_record = (
            ratings_edited_record.to_dict()
            if hasattr(ratings_edited_record, "to_dict")
            else vars(ratings_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ratings_edited_record": ratings_edited_record},
    }
    return res


async def delete_ratings_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Ratings)
    query = query.filter(and_(models.Ratings.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        ratings_deleted = record_to_delete.to_dict()
    else:
        ratings_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ratings_deleted": ratings_deleted},
    }
    return res


async def get_profiles_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))

    profiles_one = query.first()

    profiles_one = (
        (
            profiles_one.to_dict()
            if hasattr(profiles_one, "to_dict")
            else vars(profiles_one)
        )
        if profiles_one
        else profiles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_one": profiles_one},
    }
    return res


async def post_profiles(
    request: Request,
    db: Session,
    raw_data: schemas.PostProfiles,
):
    user_id: Union[int, float] = raw_data.user_id
    full_name: str = raw_data.full_name
    phone_number: str = raw_data.phone_number
    profile_photo_url: str = raw_data.profile_photo_url
    wallet_balance: float = raw_data.wallet_balance
    referral_code: str = raw_data.referral_code
    is_online: Union[int, float] = raw_data.is_online
    avg_rating: float = raw_data.avg_rating
    total_rides: Union[int, float] = raw_data.total_rides
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "full_name": full_name,
        "is_online": is_online,
        "avg_rating": avg_rating,
        "total_rides": total_rides,
        "phone_number": phone_number,
        "referral_code": referral_code,
        "updated_at_dt": updated_at_dt,
        "wallet_balance": wallet_balance,
        "profile_photo_url": profile_photo_url,
    }
    new_profiles = models.Profiles(**record_to_be_added)
    db.add(new_profiles)
    db.commit()
    db.refresh(new_profiles)
    profiles_inserted_record = new_profiles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_inserted_record": profiles_inserted_record},
    }
    return res


async def get_payments(
    request: Request,
    db: Session,
):

    query = db.query(models.Payments)

    payments_all = query.all()
    payments_all = (
        [new_data.to_dict() for new_data in payments_all]
        if payments_all
        else payments_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_all": payments_all},
    }
    return res


async def put_profiles_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutProfilesId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    full_name: str = raw_data.full_name
    phone_number: str = raw_data.phone_number
    profile_photo_url: str = raw_data.profile_photo_url
    wallet_balance: float = raw_data.wallet_balance
    referral_code: str = raw_data.referral_code
    is_online: Union[int, float] = raw_data.is_online
    avg_rating: float = raw_data.avg_rating
    total_rides: Union[int, float] = raw_data.total_rides
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))
    profiles_edited_record = query.first()

    if profiles_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "full_name": full_name,
            "is_online": is_online,
            "avg_rating": avg_rating,
            "total_rides": total_rides,
            "phone_number": phone_number,
            "referral_code": referral_code,
            "updated_at_dt": updated_at_dt,
            "wallet_balance": wallet_balance,
            "profile_photo_url": profile_photo_url,
        }.items():
            setattr(profiles_edited_record, key, value)

        db.commit()

        db.refresh(profiles_edited_record)

        profiles_edited_record = (
            profiles_edited_record.to_dict()
            if hasattr(profiles_edited_record, "to_dict")
            else vars(profiles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_edited_record": profiles_edited_record},
    }
    return res


async def get_wallet_transactions(
    request: Request,
    db: Session,
):

    query = db.query(models.WalletTransactions)

    wallet_transactions_all = query.all()
    wallet_transactions_all = (
        [new_data.to_dict() for new_data in wallet_transactions_all]
        if wallet_transactions_all
        else wallet_transactions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"wallet_transactions_all": wallet_transactions_all},
    }
    return res


async def get_wallet_transactions_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.WalletTransactions)
    query = query.filter(and_(models.WalletTransactions.id == id))

    wallet_transactions_one = query.first()

    wallet_transactions_one = (
        (
            wallet_transactions_one.to_dict()
            if hasattr(wallet_transactions_one, "to_dict")
            else vars(wallet_transactions_one)
        )
        if wallet_transactions_one
        else wallet_transactions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"wallet_transactions_one": wallet_transactions_one},
    }
    return res


async def get_vehicle_categories(
    request: Request,
    db: Session,
):

    query = db.query(models.VehicleCategories)

    vehicle_categories_all = query.all()
    vehicle_categories_all = (
        [new_data.to_dict() for new_data in vehicle_categories_all]
        if vehicle_categories_all
        else vehicle_categories_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicle_categories_all": vehicle_categories_all},
    }
    return res


async def get_vehicle_categories_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.VehicleCategories)
    query = query.filter(and_(models.VehicleCategories.id == id))

    vehicle_categories_one = query.first()

    vehicle_categories_one = (
        (
            vehicle_categories_one.to_dict()
            if hasattr(vehicle_categories_one, "to_dict")
            else vars(vehicle_categories_one)
        )
        if vehicle_categories_one
        else vehicle_categories_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicle_categories_one": vehicle_categories_one},
    }
    return res


async def post_wallet_transactions(
    request: Request,
    db: Session,
    raw_data: schemas.PostWalletTransactions,
):
    profile_id: Union[int, float] = raw_data.profile_id
    amount: float = raw_data.amount
    transaction_type: str = raw_data.transaction_type
    reference_id: Union[int, float] = raw_data.reference_id
    description: str = raw_data.description
    balance_after: float = raw_data.balance_after
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "amount": amount,
        "profile_id": profile_id,
        "description": description,
        "reference_id": reference_id,
        "balance_after": balance_after,
        "created_at_dt": created_at_dt,
        "transaction_type": transaction_type,
    }
    new_wallet_transactions = models.WalletTransactions(**record_to_be_added)
    db.add(new_wallet_transactions)
    db.commit()
    db.refresh(new_wallet_transactions)
    wallet_transactions_inserted_record = new_wallet_transactions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "wallet_transactions_inserted_record": wallet_transactions_inserted_record
        },
    }
    return res


async def post_vehicle_categories(
    request: Request,
    db: Session,
    raw_data: schemas.PostVehicleCategories,
):
    name: str = raw_data.name
    description: str = raw_data.description
    base_fare: float = raw_data.base_fare
    per_km_rate: float = raw_data.per_km_rate
    per_min_rate: float = raw_data.per_min_rate
    carbon_footprint_grams_per_km: float = raw_data.carbon_footprint_grams_per_km
    icon_url: str = raw_data.icon_url
    is_active: Union[int, float] = raw_data.is_active
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "icon_url": icon_url,
        "base_fare": base_fare,
        "is_active": is_active,
        "description": description,
        "per_km_rate": per_km_rate,
        "per_min_rate": per_min_rate,
        "created_at_dt": created_at_dt,
        "carbon_footprint_grams_per_km": carbon_footprint_grams_per_km,
    }
    new_vehicle_categories = models.VehicleCategories(**record_to_be_added)
    db.add(new_vehicle_categories)
    db.commit()
    db.refresh(new_vehicle_categories)
    vehicle_categories_inserted_record = new_vehicle_categories.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "vehicle_categories_inserted_record": vehicle_categories_inserted_record
        },
    }
    return res


async def get_promo_codes_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.PromoCodes)
    query = query.filter(and_(models.PromoCodes.id == id))

    promo_codes_one = query.first()

    promo_codes_one = (
        (
            promo_codes_one.to_dict()
            if hasattr(promo_codes_one, "to_dict")
            else vars(promo_codes_one)
        )
        if promo_codes_one
        else promo_codes_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"promo_codes_one": promo_codes_one},
    }
    return res


async def get_driver_locations(
    request: Request,
    db: Session,
):

    query = db.query(models.DriverLocations)

    driver_locations_all = query.all()
    driver_locations_all = (
        [new_data.to_dict() for new_data in driver_locations_all]
        if driver_locations_all
        else driver_locations_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"driver_locations_all": driver_locations_all},
    }
    return res


async def get_driver_locations_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.DriverLocations)
    query = query.filter(and_(models.DriverLocations.id == id))

    driver_locations_one = query.first()

    driver_locations_one = (
        (
            driver_locations_one.to_dict()
            if hasattr(driver_locations_one, "to_dict")
            else vars(driver_locations_one)
        )
        if driver_locations_one
        else driver_locations_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"driver_locations_one": driver_locations_one},
    }
    return res


async def post_promo_codes(
    request: Request,
    db: Session,
    raw_data: schemas.PostPromoCodes,
):
    code: str = raw_data.code
    discount_type: str = raw_data.discount_type
    discount_value: float = raw_data.discount_value
    max_discount_cap: float = raw_data.max_discount_cap
    min_fare_required: float = raw_data.min_fare_required
    usage_limit: Union[int, float] = raw_data.usage_limit
    usage_count: Union[int, float] = raw_data.usage_count
    valid_from_dt: str = convert_to_datetime(raw_data.valid_from_dt)
    valid_until_dt: str = convert_to_datetime(raw_data.valid_until_dt)
    is_active: Union[int, float] = raw_data.is_active
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "code": code,
        "is_active": is_active,
        "usage_count": usage_count,
        "usage_limit": usage_limit,
        "created_at_dt": created_at_dt,
        "discount_type": discount_type,
        "valid_from_dt": valid_from_dt,
        "discount_value": discount_value,
        "valid_until_dt": valid_until_dt,
        "max_discount_cap": max_discount_cap,
        "min_fare_required": min_fare_required,
    }
    new_promo_codes = models.PromoCodes(**record_to_be_added)
    db.add(new_promo_codes)
    db.commit()
    db.refresh(new_promo_codes)
    promo_codes_inserted_record = new_promo_codes.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"promo_codes_inserted_record": promo_codes_inserted_record},
    }
    return res


async def post_driver_locations(
    request: Request,
    db: Session,
    raw_data: schemas.PostDriverLocations,
):
    profile_id: Union[int, float] = raw_data.profile_id
    lat: float = raw_data.lat
    lng: float = raw_data.lng
    heading: float = raw_data.heading
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "lat": lat,
        "lng": lng,
        "heading": heading,
        "profile_id": profile_id,
        "updated_at_dt": updated_at_dt,
    }
    new_driver_locations = models.DriverLocations(**record_to_be_added)
    db.add(new_driver_locations)
    db.commit()
    db.refresh(new_driver_locations)
    driver_locations_inserted_record = new_driver_locations.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"driver_locations_inserted_record": driver_locations_inserted_record},
    }
    return res


async def get_saved_locations_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.SavedLocations)
    query = query.filter(and_(models.SavedLocations.id == id))

    saved_locations_one = query.first()

    saved_locations_one = (
        (
            saved_locations_one.to_dict()
            if hasattr(saved_locations_one, "to_dict")
            else vars(saved_locations_one)
        )
        if saved_locations_one
        else saved_locations_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"saved_locations_one": saved_locations_one},
    }
    return res


async def post_saved_locations(
    request: Request,
    db: Session,
    raw_data: schemas.PostSavedLocations,
):
    profile_id: Union[int, float] = raw_data.profile_id
    label: str = raw_data.label
    address: str = raw_data.address
    lat: float = raw_data.lat
    lng: float = raw_data.lng
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "lat": lat,
        "lng": lng,
        "label": label,
        "address": address,
        "profile_id": profile_id,
        "created_at_dt": created_at_dt,
    }
    new_saved_locations = models.SavedLocations(**record_to_be_added)
    db.add(new_saved_locations)
    db.commit()
    db.refresh(new_saved_locations)
    saved_locations_inserted_record = new_saved_locations.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"saved_locations_inserted_record": saved_locations_inserted_record},
    }
    return res


async def put_saved_locations_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutSavedLocationsId,
):
    id: str = raw_data.id
    profile_id: Union[int, float] = raw_data.profile_id
    label: str = raw_data.label
    address: str = raw_data.address
    lat: float = raw_data.lat
    lng: float = raw_data.lng
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.SavedLocations)
    query = query.filter(and_(models.SavedLocations.id == id))
    saved_locations_edited_record = query.first()

    if saved_locations_edited_record:
        for key, value in {
            "id": id,
            "lat": lat,
            "lng": lng,
            "label": label,
            "address": address,
            "profile_id": profile_id,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(saved_locations_edited_record, key, value)

        db.commit()

        db.refresh(saved_locations_edited_record)

        saved_locations_edited_record = (
            saved_locations_edited_record.to_dict()
            if hasattr(saved_locations_edited_record, "to_dict")
            else vars(saved_locations_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"saved_locations_edited_record": saved_locations_edited_record},
    }
    return res


async def delete_saved_locations_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.SavedLocations)
    query = query.filter(and_(models.SavedLocations.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        saved_locations_deleted = record_to_delete.to_dict()
    else:
        saved_locations_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"saved_locations_deleted": saved_locations_deleted},
    }
    return res


async def get_driver_vehicles_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.DriverVehicles)
    query = query.filter(and_(models.DriverVehicles.id == id))

    driver_vehicles_one = query.first()

    driver_vehicles_one = (
        (
            driver_vehicles_one.to_dict()
            if hasattr(driver_vehicles_one, "to_dict")
            else vars(driver_vehicles_one)
        )
        if driver_vehicles_one
        else driver_vehicles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"driver_vehicles_one": driver_vehicles_one},
    }
    return res


async def post_driver_vehicles(
    request: Request,
    db: Session,
    raw_data: schemas.PostDriverVehicles,
):
    profile_id: Union[int, float] = raw_data.profile_id
    vehicle_category_id: Union[int, float] = raw_data.vehicle_category_id
    make: str = raw_data.make
    model: str = raw_data.model
    year: Union[int, float] = raw_data.year
    license_plate: str = raw_data.license_plate
    color: str = raw_data.color
    is_verified: Union[int, float] = raw_data.is_verified
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "make": make,
        "year": year,
        "color": color,
        "model": model,
        "profile_id": profile_id,
        "is_verified": is_verified,
        "created_at_dt": created_at_dt,
        "license_plate": license_plate,
        "updated_at_dt": updated_at_dt,
        "vehicle_category_id": vehicle_category_id,
    }
    new_driver_vehicles = models.DriverVehicles(**record_to_be_added)
    db.add(new_driver_vehicles)
    db.commit()
    db.refresh(new_driver_vehicles)
    driver_vehicles_inserted_record = new_driver_vehicles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"driver_vehicles_inserted_record": driver_vehicles_inserted_record},
    }
    return res


async def put_driver_vehicles_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutDriverVehiclesId,
):
    id: str = raw_data.id
    profile_id: Union[int, float] = raw_data.profile_id
    vehicle_category_id: Union[int, float] = raw_data.vehicle_category_id
    make: str = raw_data.make
    model: str = raw_data.model
    year: Union[int, float] = raw_data.year
    license_plate: str = raw_data.license_plate
    color: str = raw_data.color
    is_verified: Union[int, float] = raw_data.is_verified
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.DriverVehicles)
    query = query.filter(and_(models.DriverVehicles.id == id))
    driver_vehicles_edited_record = query.first()

    if driver_vehicles_edited_record:
        for key, value in {
            "id": id,
            "make": make,
            "year": year,
            "color": color,
            "model": model,
            "profile_id": profile_id,
            "is_verified": is_verified,
            "created_at_dt": created_at_dt,
            "license_plate": license_plate,
            "updated_at_dt": updated_at_dt,
            "vehicle_category_id": vehicle_category_id,
        }.items():
            setattr(driver_vehicles_edited_record, key, value)

        db.commit()

        db.refresh(driver_vehicles_edited_record)

        driver_vehicles_edited_record = (
            driver_vehicles_edited_record.to_dict()
            if hasattr(driver_vehicles_edited_record, "to_dict")
            else vars(driver_vehicles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"driver_vehicles_edited_record": driver_vehicles_edited_record},
    }
    return res


async def delete_driver_vehicles_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.DriverVehicles)
    query = query.filter(and_(models.DriverVehicles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        driver_vehicles_deleted = record_to_delete.to_dict()
    else:
        driver_vehicles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"driver_vehicles_deleted": driver_vehicles_deleted},
    }
    return res


async def get_payments_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Payments)
    query = query.filter(and_(models.Payments.id == id))

    payments_one = query.first()

    payments_one = (
        (
            payments_one.to_dict()
            if hasattr(payments_one, "to_dict")
            else vars(payments_one)
        )
        if payments_one
        else payments_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_one": payments_one},
    }
    return res


async def post_payments(
    request: Request,
    db: Session,
    raw_data: schemas.PostPayments,
):
    ride_id: Union[int, float] = raw_data.ride_id
    payer_profile_id: Union[int, float] = raw_data.payer_profile_id
    amount: float = raw_data.amount
    method: str = raw_data.method
    status: str = raw_data.status
    promo_code_used: str = raw_data.promo_code_used
    cashback_applied: float = raw_data.cashback_applied
    transaction_ref: str = raw_data.transaction_ref
    receipt_url: str = raw_data.receipt_url
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "amount": amount,
        "method": method,
        "status": status,
        "ride_id": ride_id,
        "receipt_url": receipt_url,
        "created_at_dt": created_at_dt,
        "updated_at_dt": updated_at_dt,
        "promo_code_used": promo_code_used,
        "transaction_ref": transaction_ref,
        "cashback_applied": cashback_applied,
        "payer_profile_id": payer_profile_id,
    }
    new_payments = models.Payments(**record_to_be_added)
    db.add(new_payments)
    db.commit()
    db.refresh(new_payments)
    payments_inserted_record = new_payments.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_inserted_record": payments_inserted_record},
    }
    return res


async def put_payments_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutPaymentsId,
):
    id: str = raw_data.id
    ride_id: Union[int, float] = raw_data.ride_id
    payer_profile_id: Union[int, float] = raw_data.payer_profile_id
    amount: float = raw_data.amount
    method: str = raw_data.method
    status: str = raw_data.status
    promo_code_used: str = raw_data.promo_code_used
    cashback_applied: float = raw_data.cashback_applied
    transaction_ref: str = raw_data.transaction_ref
    receipt_url: str = raw_data.receipt_url
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.Payments)
    query = query.filter(and_(models.Payments.id == id))
    payments_edited_record = query.first()

    if payments_edited_record:
        for key, value in {
            "id": id,
            "amount": amount,
            "method": method,
            "status": status,
            "ride_id": ride_id,
            "receipt_url": receipt_url,
            "created_at_dt": created_at_dt,
            "updated_at_dt": updated_at_dt,
            "promo_code_used": promo_code_used,
            "transaction_ref": transaction_ref,
            "cashback_applied": cashback_applied,
            "payer_profile_id": payer_profile_id,
        }.items():
            setattr(payments_edited_record, key, value)

        db.commit()

        db.refresh(payments_edited_record)

        payments_edited_record = (
            payments_edited_record.to_dict()
            if hasattr(payments_edited_record, "to_dict")
            else vars(payments_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_edited_record": payments_edited_record},
    }
    return res


async def delete_payments_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Payments)
    query = query.filter(and_(models.Payments.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        payments_deleted = record_to_delete.to_dict()
    else:
        payments_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_deleted": payments_deleted},
    }
    return res


async def get_emergency_contacts_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.EmergencyContacts)
    query = query.filter(and_(models.EmergencyContacts.id == id))

    emergency_contacts_one = query.first()

    emergency_contacts_one = (
        (
            emergency_contacts_one.to_dict()
            if hasattr(emergency_contacts_one, "to_dict")
            else vars(emergency_contacts_one)
        )
        if emergency_contacts_one
        else emergency_contacts_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"emergency_contacts_one": emergency_contacts_one},
    }
    return res


async def post_emergency_contacts(
    request: Request,
    db: Session,
    raw_data: schemas.PostEmergencyContacts,
):
    profile_id: Union[int, float] = raw_data.profile_id
    contact_name: str = raw_data.contact_name
    contact_phone: str = raw_data.contact_phone
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "profile_id": profile_id,
        "contact_name": contact_name,
        "contact_phone": contact_phone,
        "created_at_dt": created_at_dt,
    }
    new_emergency_contacts = models.EmergencyContacts(**record_to_be_added)
    db.add(new_emergency_contacts)
    db.commit()
    db.refresh(new_emergency_contacts)
    emergency_contacts_inserted_record = new_emergency_contacts.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "emergency_contacts_inserted_record": emergency_contacts_inserted_record
        },
    }
    return res


async def put_emergency_contacts_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutEmergencyContactsId,
):
    id: str = raw_data.id
    profile_id: Union[int, float] = raw_data.profile_id
    contact_name: str = raw_data.contact_name
    contact_phone: str = raw_data.contact_phone
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.EmergencyContacts)
    query = query.filter(and_(models.EmergencyContacts.id == id))
    emergency_contacts_edited_record = query.first()

    if emergency_contacts_edited_record:
        for key, value in {
            "id": id,
            "profile_id": profile_id,
            "contact_name": contact_name,
            "contact_phone": contact_phone,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(emergency_contacts_edited_record, key, value)

        db.commit()

        db.refresh(emergency_contacts_edited_record)

        emergency_contacts_edited_record = (
            emergency_contacts_edited_record.to_dict()
            if hasattr(emergency_contacts_edited_record, "to_dict")
            else vars(emergency_contacts_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"emergency_contacts_edited_record": emergency_contacts_edited_record},
    }
    return res


async def delete_emergency_contacts_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.EmergencyContacts)
    query = query.filter(and_(models.EmergencyContacts.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        emergency_contacts_deleted = record_to_delete.to_dict()
    else:
        emergency_contacts_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"emergency_contacts_deleted": emergency_contacts_deleted},
    }
    return res


async def put_promo_codes_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutPromoCodesId,
):
    id: str = raw_data.id
    code: str = raw_data.code
    discount_type: str = raw_data.discount_type
    discount_value: float = raw_data.discount_value
    max_discount_cap: float = raw_data.max_discount_cap
    min_fare_required: float = raw_data.min_fare_required
    usage_limit: Union[int, float] = raw_data.usage_limit
    usage_count: Union[int, float] = raw_data.usage_count
    valid_from_dt: str = convert_to_datetime(raw_data.valid_from_dt)
    valid_until_dt: str = convert_to_datetime(raw_data.valid_until_dt)
    is_active: Union[int, float] = raw_data.is_active
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.PromoCodes)
    query = query.filter(and_(models.PromoCodes.id == id))
    promo_codes_edited_record = query.first()

    if promo_codes_edited_record:
        for key, value in {
            "id": id,
            "code": code,
            "is_active": is_active,
            "usage_count": usage_count,
            "usage_limit": usage_limit,
            "created_at_dt": created_at_dt,
            "discount_type": discount_type,
            "valid_from_dt": valid_from_dt,
            "discount_value": discount_value,
            "valid_until_dt": valid_until_dt,
            "max_discount_cap": max_discount_cap,
            "min_fare_required": min_fare_required,
        }.items():
            setattr(promo_codes_edited_record, key, value)

        db.commit()

        db.refresh(promo_codes_edited_record)

        promo_codes_edited_record = (
            promo_codes_edited_record.to_dict()
            if hasattr(promo_codes_edited_record, "to_dict")
            else vars(promo_codes_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"promo_codes_edited_record": promo_codes_edited_record},
    }
    return res


async def delete_promo_codes_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.PromoCodes)
    query = query.filter(and_(models.PromoCodes.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        promo_codes_deleted = record_to_delete.to_dict()
    else:
        promo_codes_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"promo_codes_deleted": promo_codes_deleted},
    }
    return res


async def get_users_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: str = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_login_google(
    request: Request,
    db: Session,
):

    # define client

    try:
        import httpx

        async def google_login():
            async with httpx.AsyncClient() as client:
                headers = {
                    "Authorization": "Bearer v4.public.eyJlbWFpbF9pZCI6ICJzdXJvaml0c29uYTIwMDBAZ21haWwuY29tIiwgInVzZXJfaWQiOiAiNWVhZTU5ZTljOGZhNGE3ZTg2MTE4MDVjZGIyMjRlY2UiLCAib3JnX2lkIjogIk5BIiwgInN0YXRlIjogInNpZ251cCIsICJyb2xlX25hbWUiOiAiTkEiLCAicm9sZV9pZCI6ICJOQSIsICJwbGFuX2lkIjogIjEwMSIsICJhY2NvdW50X3ZlcmlmaWVkIjogIjEiLCAiYWNjb3VudF9zdGF0dXMiOiAiMCIsICJ1c2VyX25hbWUiOiAiU3Vyb2ppdFNvbmEiLCAic2lnbnVwX3F1ZXN0aW9uIjogMCwgInRva2VuX2xpbWl0IjogbnVsbCwgInRva2VuX3R5cGUiOiAiYWNjZXNzIiwgImV4cCI6IDE3ODIwNDM1NDgsICJleHBpcnlfdGltZSI6IDE3ODIwNDM1NDh9NEwlFucJCIaIzGj5FDcZwneno1FnmKctHwRpNCjKhXlIjz1SCGDpMPPrKqrhahKwNeL8C5vTvdmXrqAn-JHcAA",
                    "Content-Type": "application/json",
                }

                res = await client.get(
                    "https://cc1fbde45ead-in-south-01.mayson.dev/sigma/api/v1/sso/auth/google/login?collection_id=coll_f6e0783045a840e0974da2941cc5f99c",
                    headers=headers,
                )

            res.raise_for_status()

            try:
                response_obj = dict(res.json())
                final_url = response_obj.get("value")
                return final_url
            except Exception as e:
                return f"https://mayson.dev/not-found?reason={str(e)}"

        return RedirectResponse(url=await google_login())
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def put_vehicle_categories_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutVehicleCategoriesId,
):
    id: str = raw_data.id
    name: str = raw_data.name
    description: str = raw_data.description
    base_fare: float = raw_data.base_fare
    per_km_rate: float = raw_data.per_km_rate
    per_min_rate: float = raw_data.per_min_rate
    carbon_footprint_grams_per_km: float = raw_data.carbon_footprint_grams_per_km
    icon_url: str = raw_data.icon_url
    is_active: Union[int, float] = raw_data.is_active
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.VehicleCategories)
    query = query.filter(and_(models.VehicleCategories.id == id))
    vehicle_categories_edited_record = query.first()

    if vehicle_categories_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "icon_url": icon_url,
            "base_fare": base_fare,
            "is_active": is_active,
            "description": description,
            "per_km_rate": per_km_rate,
            "per_min_rate": per_min_rate,
            "created_at_dt": created_at_dt,
            "carbon_footprint_grams_per_km": carbon_footprint_grams_per_km,
        }.items():
            setattr(vehicle_categories_edited_record, key, value)

        db.commit()

        db.refresh(vehicle_categories_edited_record)

        vehicle_categories_edited_record = (
            vehicle_categories_edited_record.to_dict()
            if hasattr(vehicle_categories_edited_record, "to_dict")
            else vars(vehicle_categories_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicle_categories_edited_record": vehicle_categories_edited_record},
    }
    return res


async def put_driver_locations_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutDriverLocationsId,
):
    id: str = raw_data.id
    profile_id: Union[int, float] = raw_data.profile_id
    lat: float = raw_data.lat
    lng: float = raw_data.lng
    heading: float = raw_data.heading
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.DriverLocations)
    query = query.filter(and_(models.DriverLocations.id == id))
    driver_locations_edited_record = query.first()

    if driver_locations_edited_record:
        for key, value in {
            "id": id,
            "lat": lat,
            "lng": lng,
            "heading": heading,
            "profile_id": profile_id,
            "updated_at_dt": updated_at_dt,
        }.items():
            setattr(driver_locations_edited_record, key, value)

        db.commit()

        db.refresh(driver_locations_edited_record)

        driver_locations_edited_record = (
            driver_locations_edited_record.to_dict()
            if hasattr(driver_locations_edited_record, "to_dict")
            else vars(driver_locations_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"driver_locations_edited_record": driver_locations_edited_record},
    }
    return res


async def put_wallet_transactions_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutWalletTransactionsId,
):
    id: str = raw_data.id
    profile_id: Union[int, float] = raw_data.profile_id
    amount: float = raw_data.amount
    transaction_type: str = raw_data.transaction_type
    reference_id: Union[int, float] = raw_data.reference_id
    description: str = raw_data.description
    balance_after: float = raw_data.balance_after
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.WalletTransactions)
    query = query.filter(and_(models.WalletTransactions.id == id))
    wallet_transactions_edited_record = query.first()

    if wallet_transactions_edited_record:
        for key, value in {
            "id": id,
            "amount": amount,
            "profile_id": profile_id,
            "description": description,
            "reference_id": reference_id,
            "balance_after": balance_after,
            "created_at_dt": created_at_dt,
            "transaction_type": transaction_type,
        }.items():
            setattr(wallet_transactions_edited_record, key, value)

        db.commit()

        db.refresh(wallet_transactions_edited_record)

        wallet_transactions_edited_record = (
            wallet_transactions_edited_record.to_dict()
            if hasattr(wallet_transactions_edited_record, "to_dict")
            else vars(wallet_transactions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "wallet_transactions_edited_record": wallet_transactions_edited_record
        },
    }
    return res


async def delete_driver_locations_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.DriverLocations)
    query = query.filter(and_(models.DriverLocations.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        driver_locations_deleted = record_to_delete.to_dict()
    else:
        driver_locations_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"driver_locations_deleted": driver_locations_deleted},
    }
    return res


async def get_fare_negotiations_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.FareNegotiations)
    query = query.filter(and_(models.FareNegotiations.id == id))

    fare_negotiations_one = query.first()

    fare_negotiations_one = (
        (
            fare_negotiations_one.to_dict()
            if hasattr(fare_negotiations_one, "to_dict")
            else vars(fare_negotiations_one)
        )
        if fare_negotiations_one
        else fare_negotiations_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"fare_negotiations_one": fare_negotiations_one},
    }
    return res


async def post_fare_negotiations(
    request: Request,
    db: Session,
    raw_data: schemas.PostFareNegotiations,
):
    ride_id: Union[int, float] = raw_data.ride_id
    offered_by_profile_id: Union[int, float] = raw_data.offered_by_profile_id
    offer_amount: float = raw_data.offer_amount
    note: str = raw_data.note
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "note": note,
        "status": status,
        "ride_id": ride_id,
        "offer_amount": offer_amount,
        "created_at_dt": created_at_dt,
        "offered_by_profile_id": offered_by_profile_id,
    }
    new_fare_negotiations = models.FareNegotiations(**record_to_be_added)
    db.add(new_fare_negotiations)
    db.commit()
    db.refresh(new_fare_negotiations)
    fare_negotiations_inserted_record = new_fare_negotiations.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "fare_negotiations_inserted_record": fare_negotiations_inserted_record
        },
    }
    return res


async def put_fare_negotiations_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutFareNegotiationsId,
):
    id: str = raw_data.id
    ride_id: Union[int, float] = raw_data.ride_id
    offered_by_profile_id: Union[int, float] = raw_data.offered_by_profile_id
    offer_amount: float = raw_data.offer_amount
    note: str = raw_data.note
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.FareNegotiations)
    query = query.filter(and_(models.FareNegotiations.id == id))
    fare_negotiations_edited_record = query.first()

    if fare_negotiations_edited_record:
        for key, value in {
            "id": id,
            "note": note,
            "status": status,
            "ride_id": ride_id,
            "offer_amount": offer_amount,
            "created_at_dt": created_at_dt,
            "offered_by_profile_id": offered_by_profile_id,
        }.items():
            setattr(fare_negotiations_edited_record, key, value)

        db.commit()

        db.refresh(fare_negotiations_edited_record)

        fare_negotiations_edited_record = (
            fare_negotiations_edited_record.to_dict()
            if hasattr(fare_negotiations_edited_record, "to_dict")
            else vars(fare_negotiations_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"fare_negotiations_edited_record": fare_negotiations_edited_record},
    }
    return res


async def delete_fare_negotiations_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.FareNegotiations)
    query = query.filter(and_(models.FareNegotiations.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        fare_negotiations_deleted = record_to_delete.to_dict()
    else:
        fare_negotiations_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"fare_negotiations_deleted": fare_negotiations_deleted},
    }
    return res


async def put_rides_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutRidesId,
):
    id: str = raw_data.id
    rider_id: Union[int, float] = raw_data.rider_id
    driver_id: Union[int, float] = raw_data.driver_id
    vehicle_category_id: Union[int, float] = raw_data.vehicle_category_id
    pickup_lat: float = raw_data.pickup_lat
    pickup_lng: float = raw_data.pickup_lng
    pickup_address: str = raw_data.pickup_address
    drop_lat: float = raw_data.drop_lat
    drop_lng: float = raw_data.drop_lng
    drop_address: str = raw_data.drop_address
    vehicle_type: str = raw_data.vehicle_type
    fare_offered: float = raw_data.fare_offered
    fare_final: float = raw_data.fare_final
    fare_mode: str = raw_data.fare_mode
    estimated_distance_km: float = raw_data.estimated_distance_km
    estimated_duration_min: Union[int, float] = raw_data.estimated_duration_min
    surge_multiplier: float = raw_data.surge_multiplier
    status: str = raw_data.status
    otp: str = raw_data.otp
    is_sos_triggered: Union[int, float] = raw_data.is_sos_triggered
    live_share_token: str = raw_data.live_share_token
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    accepted_at_dt: str = convert_to_datetime(raw_data.accepted_at_dt)
    started_at_dt: str = convert_to_datetime(raw_data.started_at_dt)
    completed_at_dt: str = convert_to_datetime(raw_data.completed_at_dt)
    cancelled_at_dt: str = convert_to_datetime(raw_data.cancelled_at_dt)

    query = db.query(models.Rides)
    query = query.filter(and_(models.Rides.id == id))
    rides_edited_record = query.first()

    if rides_edited_record:
        for key, value in {
            "id": id,
            "otp": otp,
            "status": status,
            "drop_lat": drop_lat,
            "drop_lng": drop_lng,
            "rider_id": rider_id,
            "driver_id": driver_id,
            "fare_mode": fare_mode,
            "fare_final": fare_final,
            "pickup_lat": pickup_lat,
            "pickup_lng": pickup_lng,
            "drop_address": drop_address,
            "fare_offered": fare_offered,
            "vehicle_type": vehicle_type,
            "created_at_dt": created_at_dt,
            "started_at_dt": started_at_dt,
            "accepted_at_dt": accepted_at_dt,
            "pickup_address": pickup_address,
            "cancelled_at_dt": cancelled_at_dt,
            "completed_at_dt": completed_at_dt,
            "is_sos_triggered": is_sos_triggered,
            "live_share_token": live_share_token,
            "surge_multiplier": surge_multiplier,
            "vehicle_category_id": vehicle_category_id,
            "estimated_distance_km": estimated_distance_km,
            "estimated_duration_min": estimated_duration_min,
        }.items():
            setattr(rides_edited_record, key, value)

        db.commit()

        db.refresh(rides_edited_record)

        rides_edited_record = (
            rides_edited_record.to_dict()
            if hasattr(rides_edited_record, "to_dict")
            else vars(rides_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rides_edited_record": rides_edited_record},
    }
    return res


async def delete_rides_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Rides)
    query = query.filter(and_(models.Rides.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        rides_deleted = record_to_delete.to_dict()
    else:
        rides_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rides_deleted": rides_deleted},
    }
    return res


async def delete_wallet_transactions_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.WalletTransactions)
    query = query.filter(and_(models.WalletTransactions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        wallet_transactions_deleted = record_to_delete.to_dict()
    else:
        wallet_transactions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"wallet_transactions_deleted": wallet_transactions_deleted},
    }
    return res


async def put_otp_verifications_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutOtpVerificationsId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    phone_number: str = raw_data.phone_number
    otp_code: str = raw_data.otp_code
    is_used: Union[int, float] = raw_data.is_used
    expires_at_dt: str = convert_to_datetime(raw_data.expires_at_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.OtpVerifications)
    query = query.filter(and_(models.OtpVerifications.id == id))
    otp_verifications_edited_record = query.first()

    if otp_verifications_edited_record:
        for key, value in {
            "id": id,
            "is_used": is_used,
            "user_id": user_id,
            "otp_code": otp_code,
            "phone_number": phone_number,
            "created_at_dt": created_at_dt,
            "expires_at_dt": expires_at_dt,
        }.items():
            setattr(otp_verifications_edited_record, key, value)

        db.commit()

        db.refresh(otp_verifications_edited_record)

        otp_verifications_edited_record = (
            otp_verifications_edited_record.to_dict()
            if hasattr(otp_verifications_edited_record, "to_dict")
            else vars(otp_verifications_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"otp_verifications_edited_record": otp_verifications_edited_record},
    }
    return res


async def delete_otp_verifications_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.OtpVerifications)
    query = query.filter(and_(models.OtpVerifications.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        otp_verifications_deleted = record_to_delete.to_dict()
    else:
        otp_verifications_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"otp_verifications_deleted": otp_verifications_deleted},
    }
    return res


async def delete_vehicle_categories_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.VehicleCategories)
    query = query.filter(and_(models.VehicleCategories.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        vehicle_categories_deleted = record_to_delete.to_dict()
    else:
        vehicle_categories_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicle_categories_deleted": vehicle_categories_deleted},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_callback(
    request: Request,
    db: Session,
):

    user_identity: str = "i"

    user_password: str = "top_secret_area_51"

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(user_password)

    # get user email from request

    try:
        param_obj = dict(request.query_params)

        not_found_page = "https://mayson.dev/not-found"
        user_identity = param_obj.get(
            "user_email", "no-user-identity-received-from-backend"
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))
    has_a_record = query.count() > 0

    if has_a_record:
        pass

    else:

        record_to_be_added = {"email": user_identity, "password": encrypt_pass}
        new_users = models.Users(**record_to_be_added)
        db.add(new_users)
        db.commit()
        db.refresh(new_users)
        post_user_record = new_users.to_dict()

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """Dqo1G3L0wXC9O-XFPQoG36qDms3PL-IDqsTULqgBM_c="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    # define client

    try:
        request_token = generated_jwt or "no-generated-jwt"
        request_provider = param_obj.get("provider", "no-provider-from-backend")
        final_url = f'{param_obj.get("frontend-redirect", not_found_page)}?token={request_token}&provider={request_provider}'

        return RedirectResponse(url=final_url)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_login(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserLogin,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    oneRecord = query.first()

    oneRecord = (
        (oneRecord.to_dict() if hasattr(oneRecord, "to_dict") else vars(oneRecord))
        if oneRecord
        else oneRecord
    )

    if oneRecord:
        from passlib.hash import md5_crypt

        password_hash_mayson = oneRecord["password"]
        password_valid = md5_crypt.verify(password, password_hash_mayson)
        if password_valid:
            validated_password = True
        else:
            validated_password = False
    else:
        validated_password = False

    login_status: str = "Login initiated"

    if validated_password:

        login_status = "Login success"

    else:

        raise HTTPException(status_code=401, detail="Bad credentials.")

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """Dqo1G3L0wXC9O-XFPQoG36qDms3PL-IDqsTULqgBM_c="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    login_status = "Login successful"

    res = {
        "status": 200,
        "message": "Login successful",
        "data": {"jwt": generated_jwt, "login_status": login_status},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_me(
    request: Request,
    db: Session,
):

    # get auth header

    try:
        auth_header = request.headers.get("authorization")
        auth_header = (
            auth_header[7:]
            if auth_header and auth_header.lower().startswith("bearer ")
            else auth_header
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    import jwt

    try:
        user_profile = jwt.decode(
            auth_header,
            """Dqo1G3L0wXC9O-XFPQoG36qDms3PL-IDqsTULqgBM_c=""",
            algorithms=["HS256"],
        )
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired.")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token.")

    # profile_data = user_profile["data"]

    try:
        profile_data = user_profile["data"]
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"user_profile": profile_data},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_register(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserRegister,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    existing_record = query.first()

    existing_record = (
        (
            existing_record.to_dict()
            if hasattr(existing_record, "to_dict")
            else vars(existing_record)
        )
        if existing_record
        else existing_record
    )

    if existing_record:

        raise HTTPException(status_code=400, detail="User already exists.")
    else:
        pass

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(password)

    record_to_be_added = {"email": email, "password": encrypt_pass}
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    post_user_record = new_users.to_dict()

    res = {"status": 200, "message": "User registered successfully", "data": {}}
    return res


async def get_referrals_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Referrals)
    query = query.filter(and_(models.Referrals.id == id))

    referrals_one = query.first()

    referrals_one = (
        (
            referrals_one.to_dict()
            if hasattr(referrals_one, "to_dict")
            else vars(referrals_one)
        )
        if referrals_one
        else referrals_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"referrals_one": referrals_one},
    }
    return res


async def post_referrals(
    request: Request,
    db: Session,
    raw_data: schemas.PostReferrals,
):
    referrer_profile_id: Union[int, float] = raw_data.referrer_profile_id
    referred_profile_id: Union[int, float] = raw_data.referred_profile_id
    bonus_credited: float = raw_data.bonus_credited
    is_bonus_paid: Union[int, float] = raw_data.is_bonus_paid
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "created_at_dt": created_at_dt,
        "is_bonus_paid": is_bonus_paid,
        "bonus_credited": bonus_credited,
        "referred_profile_id": referred_profile_id,
        "referrer_profile_id": referrer_profile_id,
    }
    new_referrals = models.Referrals(**record_to_be_added)
    db.add(new_referrals)
    db.commit()
    db.refresh(new_referrals)
    referrals_inserted_record = new_referrals.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"referrals_inserted_record": referrals_inserted_record},
    }
    return res


async def put_referrals_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutReferralsId,
):
    id: str = raw_data.id
    referrer_profile_id: Union[int, float] = raw_data.referrer_profile_id
    referred_profile_id: Union[int, float] = raw_data.referred_profile_id
    bonus_credited: float = raw_data.bonus_credited
    is_bonus_paid: Union[int, float] = raw_data.is_bonus_paid
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Referrals)
    query = query.filter(and_(models.Referrals.id == id))
    referrals_edited_record = query.first()

    if referrals_edited_record:
        for key, value in {
            "id": id,
            "created_at_dt": created_at_dt,
            "is_bonus_paid": is_bonus_paid,
            "bonus_credited": bonus_credited,
            "referred_profile_id": referred_profile_id,
            "referrer_profile_id": referrer_profile_id,
        }.items():
            setattr(referrals_edited_record, key, value)

        db.commit()

        db.refresh(referrals_edited_record)

        referrals_edited_record = (
            referrals_edited_record.to_dict()
            if hasattr(referrals_edited_record, "to_dict")
            else vars(referrals_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"referrals_edited_record": referrals_edited_record},
    }
    return res


async def delete_referrals_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Referrals)
    query = query.filter(and_(models.Referrals.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        referrals_deleted = record_to_delete.to_dict()
    else:
        referrals_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"referrals_deleted": referrals_deleted},
    }
    return res


async def get_surge_zones_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.SurgeZones)
    query = query.filter(and_(models.SurgeZones.id == id))

    surge_zones_one = query.first()

    surge_zones_one = (
        (
            surge_zones_one.to_dict()
            if hasattr(surge_zones_one, "to_dict")
            else vars(surge_zones_one)
        )
        if surge_zones_one
        else surge_zones_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"surge_zones_one": surge_zones_one},
    }
    return res


async def post_surge_zones(
    request: Request,
    db: Session,
    raw_data: schemas.PostSurgeZones,
):
    zone_name: str = raw_data.zone_name
    center_lat: float = raw_data.center_lat
    center_lng: float = raw_data.center_lng
    radius_km: float = raw_data.radius_km
    multiplier: float = raw_data.multiplier
    is_active: Union[int, float] = raw_data.is_active
    valid_from_dt: str = convert_to_datetime(raw_data.valid_from_dt)
    valid_until_dt: str = convert_to_datetime(raw_data.valid_until_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "is_active": is_active,
        "radius_km": radius_km,
        "zone_name": zone_name,
        "center_lat": center_lat,
        "center_lng": center_lng,
        "multiplier": multiplier,
        "created_at_dt": created_at_dt,
        "valid_from_dt": valid_from_dt,
        "valid_until_dt": valid_until_dt,
    }
    new_surge_zones = models.SurgeZones(**record_to_be_added)
    db.add(new_surge_zones)
    db.commit()
    db.refresh(new_surge_zones)
    surge_zones_inserted_record = new_surge_zones.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"surge_zones_inserted_record": surge_zones_inserted_record},
    }
    return res


async def put_surge_zones_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutSurgeZonesId,
):
    id: str = raw_data.id
    zone_name: str = raw_data.zone_name
    center_lat: float = raw_data.center_lat
    center_lng: float = raw_data.center_lng
    radius_km: float = raw_data.radius_km
    multiplier: float = raw_data.multiplier
    is_active: Union[int, float] = raw_data.is_active
    valid_from_dt: str = convert_to_datetime(raw_data.valid_from_dt)
    valid_until_dt: str = convert_to_datetime(raw_data.valid_until_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.SurgeZones)
    query = query.filter(and_(models.SurgeZones.id == id))
    surge_zones_edited_record = query.first()

    if surge_zones_edited_record:
        for key, value in {
            "id": id,
            "is_active": is_active,
            "radius_km": radius_km,
            "zone_name": zone_name,
            "center_lat": center_lat,
            "center_lng": center_lng,
            "multiplier": multiplier,
            "created_at_dt": created_at_dt,
            "valid_from_dt": valid_from_dt,
            "valid_until_dt": valid_until_dt,
        }.items():
            setattr(surge_zones_edited_record, key, value)

        db.commit()

        db.refresh(surge_zones_edited_record)

        surge_zones_edited_record = (
            surge_zones_edited_record.to_dict()
            if hasattr(surge_zones_edited_record, "to_dict")
            else vars(surge_zones_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"surge_zones_edited_record": surge_zones_edited_record},
    }
    return res


async def delete_surge_zones_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.SurgeZones)
    query = query.filter(and_(models.SurgeZones.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        surge_zones_deleted = record_to_delete.to_dict()
    else:
        surge_zones_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"surge_zones_deleted": surge_zones_deleted},
    }
    return res


async def delete_profiles_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        profiles_deleted = record_to_delete.to_dict()
    else:
        profiles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_deleted": profiles_deleted},
    }
    return res
