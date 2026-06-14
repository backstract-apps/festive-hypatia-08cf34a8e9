from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class DriverLocations(BaseModel):
    profile_id: int
    lat: float
    lng: float
    heading: Optional[float]=None
    updated_at_dt: Optional[Any]=None


class ReadDriverLocations(BaseModel):
    profile_id: int
    lat: float
    lng: float
    heading: Optional[float]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class DriverVehicles(BaseModel):
    profile_id: int
    vehicle_category_id: int
    make: str
    model: str
    year: int
    license_plate: str
    color: Optional[str]=None
    is_verified: int
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadDriverVehicles(BaseModel):
    profile_id: int
    vehicle_category_id: int
    make: str
    model: str
    year: int
    license_plate: str
    color: Optional[str]=None
    is_verified: int
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class EmergencyContacts(BaseModel):
    profile_id: int
    contact_name: str
    contact_phone: str
    created_at_dt: Optional[Any]=None


class ReadEmergencyContacts(BaseModel):
    profile_id: int
    contact_name: str
    contact_phone: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class FareNegotiations(BaseModel):
    ride_id: int
    offered_by_profile_id: int
    offer_amount: float
    note: Optional[str]=None
    status: str
    created_at_dt: Optional[Any]=None


class ReadFareNegotiations(BaseModel):
    ride_id: int
    offered_by_profile_id: int
    offer_amount: float
    note: Optional[str]=None
    status: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class OtpVerifications(BaseModel):
    user_id: int
    phone_number: str
    otp_code: str
    is_used: int
    expires_at_dt: Any
    created_at_dt: Optional[Any]=None


class ReadOtpVerifications(BaseModel):
    user_id: int
    phone_number: str
    otp_code: str
    is_used: int
    expires_at_dt: Any
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Payments(BaseModel):
    ride_id: int
    payer_profile_id: int
    amount: float
    method: str
    status: str
    promo_code_used: Optional[str]=None
    cashback_applied: Optional[float]=None
    transaction_ref: Optional[str]=None
    receipt_url: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadPayments(BaseModel):
    ride_id: int
    payer_profile_id: int
    amount: float
    method: str
    status: str
    promo_code_used: Optional[str]=None
    cashback_applied: Optional[float]=None
    transaction_ref: Optional[str]=None
    receipt_url: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Profiles(BaseModel):
    user_id: int
    full_name: str
    phone_number: str
    profile_photo_url: Optional[str]=None
    wallet_balance: float
    referral_code: Optional[str]=None
    is_online: int
    avg_rating: Optional[float]=None
    total_rides: int
    updated_at_dt: Optional[Any]=None


class ReadProfiles(BaseModel):
    user_id: int
    full_name: str
    phone_number: str
    profile_photo_url: Optional[str]=None
    wallet_balance: float
    referral_code: Optional[str]=None
    is_online: int
    avg_rating: Optional[float]=None
    total_rides: int
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class PromoCodes(BaseModel):
    code: str
    discount_type: str
    discount_value: float
    max_discount_cap: Optional[float]=None
    min_fare_required: Optional[float]=None
    usage_limit: Optional[Union[int, float]]=None
    usage_count: int
    valid_from_dt: Any
    valid_until_dt: Any
    is_active: int
    created_at_dt: Optional[Any]=None


class ReadPromoCodes(BaseModel):
    code: str
    discount_type: str
    discount_value: float
    max_discount_cap: Optional[float]=None
    min_fare_required: Optional[float]=None
    usage_limit: Optional[Union[int, float]]=None
    usage_count: int
    valid_from_dt: Any
    valid_until_dt: Any
    is_active: int
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Ratings(BaseModel):
    ride_id: int
    rated_by_user_id: int
    rated_user_id: int
    score: int
    tags: Optional[str]=None
    comment: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadRatings(BaseModel):
    ride_id: int
    rated_by_user_id: int
    rated_user_id: int
    score: int
    tags: Optional[str]=None
    comment: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Referrals(BaseModel):
    referrer_profile_id: int
    referred_profile_id: int
    bonus_credited: float
    is_bonus_paid: int
    created_at_dt: Optional[Any]=None


class ReadReferrals(BaseModel):
    referrer_profile_id: int
    referred_profile_id: int
    bonus_credited: float
    is_bonus_paid: int
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Rides(BaseModel):
    rider_id: int
    driver_id: Optional[Union[int, float]]=None
    vehicle_category_id: Optional[Union[int, float]]=None
    pickup_lat: float
    pickup_lng: float
    pickup_address: str
    drop_lat: float
    drop_lng: float
    drop_address: str
    vehicle_type: str
    fare_offered: Optional[float]=None
    fare_final: Optional[float]=None
    fare_mode: str
    estimated_distance_km: Optional[float]=None
    estimated_duration_min: Optional[Union[int, float]]=None
    surge_multiplier: Optional[float]=None
    status: str
    otp: Optional[str]=None
    is_sos_triggered: int
    live_share_token: Optional[str]=None
    created_at_dt: Optional[Any]=None
    accepted_at_dt: Optional[Any]=None
    started_at_dt: Optional[Any]=None
    completed_at_dt: Optional[Any]=None
    cancelled_at_dt: Optional[Any]=None


class ReadRides(BaseModel):
    rider_id: int
    driver_id: Optional[Union[int, float]]=None
    vehicle_category_id: Optional[Union[int, float]]=None
    pickup_lat: float
    pickup_lng: float
    pickup_address: str
    drop_lat: float
    drop_lng: float
    drop_address: str
    vehicle_type: str
    fare_offered: Optional[float]=None
    fare_final: Optional[float]=None
    fare_mode: str
    estimated_distance_km: Optional[float]=None
    estimated_duration_min: Optional[Union[int, float]]=None
    surge_multiplier: Optional[float]=None
    status: str
    otp: Optional[str]=None
    is_sos_triggered: int
    live_share_token: Optional[str]=None
    created_at_dt: Optional[Any]=None
    accepted_at_dt: Optional[Any]=None
    started_at_dt: Optional[Any]=None
    completed_at_dt: Optional[Any]=None
    cancelled_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class SavedLocations(BaseModel):
    profile_id: int
    label: str
    address: str
    lat: float
    lng: float
    created_at_dt: Optional[Any]=None


class ReadSavedLocations(BaseModel):
    profile_id: int
    label: str
    address: str
    lat: float
    lng: float
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class SosEvents(BaseModel):
    ride_id: int
    triggered_by_profile_id: int
    lat: Optional[float]=None
    lng: Optional[float]=None
    contacts_notified: int
    is_resolved: int
    support_notified_at_dt: Optional[Any]=None
    resolved_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadSosEvents(BaseModel):
    ride_id: int
    triggered_by_profile_id: int
    lat: Optional[float]=None
    lng: Optional[float]=None
    contacts_notified: int
    is_resolved: int
    support_notified_at_dt: Optional[Any]=None
    resolved_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class SurgeZones(BaseModel):
    zone_name: str
    center_lat: float
    center_lng: float
    radius_km: float
    multiplier: float
    is_active: int
    valid_from_dt: Any
    valid_until_dt: Any
    created_at_dt: Optional[Any]=None


class ReadSurgeZones(BaseModel):
    zone_name: str
    center_lat: float
    center_lng: float
    radius_km: float
    multiplier: float
    is_active: int
    valid_from_dt: Any
    valid_until_dt: Any
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class VehicleCategories(BaseModel):
    name: str
    description: Optional[str]=None
    base_fare: float
    per_km_rate: float
    per_min_rate: float
    carbon_footprint_grams_per_km: Optional[float]=None
    icon_url: Optional[str]=None
    is_active: int
    created_at_dt: Optional[Any]=None


class ReadVehicleCategories(BaseModel):
    name: str
    description: Optional[str]=None
    base_fare: float
    per_km_rate: float
    per_min_rate: float
    carbon_footprint_grams_per_km: Optional[float]=None
    icon_url: Optional[str]=None
    is_active: int
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class WalletTransactions(BaseModel):
    profile_id: int
    amount: float
    transaction_type: str
    reference_id: Optional[Union[int, float]]=None
    description: Optional[str]=None
    balance_after: float
    created_at_dt: Optional[Any]=None


class ReadWalletTransactions(BaseModel):
    profile_id: int
    amount: float
    transaction_type: str
    reference_id: Optional[Union[int, float]]=None
    description: Optional[str]=None
    balance_after: float
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostRides(BaseModel):
    rider_id: Union[int, float] = Field(...)
    driver_id: Optional[Union[int, float]]=None
    vehicle_category_id: Optional[Union[int, float]]=None
    pickup_lat: Any = Field(...)
    pickup_lng: Any = Field(...)
    pickup_address: str = Field(..., max_length=100)
    drop_lat: Any = Field(...)
    drop_lng: Any = Field(...)
    drop_address: str = Field(..., max_length=100)
    vehicle_type: str = Field(..., max_length=20)
    fare_offered: Optional[Any]=None
    fare_final: Optional[Any]=None
    fare_mode: str = Field(..., max_length=20)
    estimated_distance_km: Optional[Any]=None
    estimated_duration_min: Optional[Union[int, float]]=None
    surge_multiplier: Optional[Any]=None
    status: str = Field(..., max_length=20)
    otp: Optional[str]=None
    is_sos_triggered: Union[int, float] = Field(...)
    live_share_token: Optional[str]=None
    created_at_dt: Optional[str]=None
    accepted_at_dt: Optional[str]=None
    started_at_dt: Optional[str]=None
    completed_at_dt: Optional[str]=None
    cancelled_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostOtpVerifications(BaseModel):
    user_id: Union[int, float] = Field(...)
    phone_number: str = Field(..., max_length=20)
    otp_code: str = Field(..., max_length=10)
    is_used: Union[int, float] = Field(...)
    expires_at_dt: str = Field(..., max_length=100)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostSosEvents(BaseModel):
    ride_id: Union[int, float] = Field(...)
    triggered_by_profile_id: Union[int, float] = Field(...)
    lat: Optional[Any]=None
    lng: Optional[Any]=None
    contacts_notified: Union[int, float] = Field(...)
    is_resolved: Union[int, float] = Field(...)
    support_notified_at_dt: Optional[str]=None
    resolved_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutSosEventsId(BaseModel):
    id: str = Field(..., max_length=100)
    ride_id: Union[int, float] = Field(...)
    triggered_by_profile_id: Union[int, float] = Field(...)
    lat: Optional[Any]=None
    lng: Optional[Any]=None
    contacts_notified: Union[int, float] = Field(...)
    is_resolved: Union[int, float] = Field(...)
    support_notified_at_dt: Optional[str]=None
    resolved_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostRatings(BaseModel):
    ride_id: Union[int, float] = Field(...)
    rated_by_user_id: Union[int, float] = Field(...)
    rated_user_id: Union[int, float] = Field(...)
    score: Union[int, float] = Field(...)
    tags: Optional[str]=None
    comment: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutRatingsId(BaseModel):
    id: str = Field(..., max_length=100)
    ride_id: Union[int, float] = Field(...)
    rated_by_user_id: Union[int, float] = Field(...)
    rated_user_id: Union[int, float] = Field(...)
    score: Union[int, float] = Field(...)
    tags: Optional[str]=None
    comment: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProfiles(BaseModel):
    user_id: Union[int, float] = Field(...)
    full_name: str = Field(..., max_length=100)
    phone_number: str = Field(..., max_length=20)
    profile_photo_url: Optional[str]=None
    wallet_balance: Any = Field(...)
    referral_code: Optional[str]=None
    is_online: Union[int, float] = Field(...)
    avg_rating: Optional[Any]=None
    total_rides: Union[int, float] = Field(...)
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProfilesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    full_name: str = Field(..., max_length=100)
    phone_number: str = Field(..., max_length=20)
    profile_photo_url: Optional[str]=None
    wallet_balance: Any = Field(...)
    referral_code: Optional[str]=None
    is_online: Union[int, float] = Field(...)
    avg_rating: Optional[Any]=None
    total_rides: Union[int, float] = Field(...)
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostWalletTransactions(BaseModel):
    profile_id: Union[int, float] = Field(...)
    amount: Any = Field(...)
    transaction_type: str = Field(..., max_length=30)
    reference_id: Optional[Union[int, float]]=None
    description: Optional[str]=None
    balance_after: Any = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostVehicleCategories(BaseModel):
    name: str = Field(..., max_length=50)
    description: Optional[str]=None
    base_fare: Any = Field(...)
    per_km_rate: Any = Field(...)
    per_min_rate: Any = Field(...)
    carbon_footprint_grams_per_km: Optional[Any]=None
    icon_url: Optional[str]=None
    is_active: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPromoCodes(BaseModel):
    code: str = Field(..., max_length=50)
    discount_type: str = Field(..., max_length=20)
    discount_value: Any = Field(...)
    max_discount_cap: Optional[Any]=None
    min_fare_required: Optional[Any]=None
    usage_limit: Optional[Union[int, float]]=None
    usage_count: Union[int, float] = Field(...)
    valid_from_dt: str = Field(..., max_length=100)
    valid_until_dt: str = Field(..., max_length=100)
    is_active: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostDriverLocations(BaseModel):
    profile_id: Union[int, float] = Field(...)
    lat: Any = Field(...)
    lng: Any = Field(...)
    heading: Optional[Any]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostSavedLocations(BaseModel):
    profile_id: Union[int, float] = Field(...)
    label: str = Field(..., max_length=50)
    address: str = Field(..., max_length=100)
    lat: Any = Field(...)
    lng: Any = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutSavedLocationsId(BaseModel):
    id: str = Field(..., max_length=100)
    profile_id: Union[int, float] = Field(...)
    label: str = Field(..., max_length=50)
    address: str = Field(..., max_length=100)
    lat: Any = Field(...)
    lng: Any = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostDriverVehicles(BaseModel):
    profile_id: Union[int, float] = Field(...)
    vehicle_category_id: Union[int, float] = Field(...)
    make: str = Field(..., max_length=50)
    model: str = Field(..., max_length=50)
    year: Union[int, float] = Field(...)
    license_plate: str = Field(..., max_length=20)
    color: Optional[str]=None
    is_verified: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutDriverVehiclesId(BaseModel):
    id: str = Field(..., max_length=100)
    profile_id: Union[int, float] = Field(...)
    vehicle_category_id: Union[int, float] = Field(...)
    make: str = Field(..., max_length=50)
    model: str = Field(..., max_length=50)
    year: Union[int, float] = Field(...)
    license_plate: str = Field(..., max_length=20)
    color: Optional[str]=None
    is_verified: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPayments(BaseModel):
    ride_id: Union[int, float] = Field(...)
    payer_profile_id: Union[int, float] = Field(...)
    amount: Any = Field(...)
    method: str = Field(..., max_length=20)
    status: str = Field(..., max_length=20)
    promo_code_used: Optional[str]=None
    cashback_applied: Optional[Any]=None
    transaction_ref: Optional[str]=None
    receipt_url: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPaymentsId(BaseModel):
    id: str = Field(..., max_length=100)
    ride_id: Union[int, float] = Field(...)
    payer_profile_id: Union[int, float] = Field(...)
    amount: Any = Field(...)
    method: str = Field(..., max_length=20)
    status: str = Field(..., max_length=20)
    promo_code_used: Optional[str]=None
    cashback_applied: Optional[Any]=None
    transaction_ref: Optional[str]=None
    receipt_url: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostEmergencyContacts(BaseModel):
    profile_id: Union[int, float] = Field(...)
    contact_name: str = Field(..., max_length=100)
    contact_phone: str = Field(..., max_length=20)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutEmergencyContactsId(BaseModel):
    id: str = Field(..., max_length=100)
    profile_id: Union[int, float] = Field(...)
    contact_name: str = Field(..., max_length=100)
    contact_phone: str = Field(..., max_length=20)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPromoCodesId(BaseModel):
    id: str = Field(..., max_length=100)
    code: str = Field(..., max_length=50)
    discount_type: str = Field(..., max_length=20)
    discount_value: Any = Field(...)
    max_discount_cap: Optional[Any]=None
    min_fare_required: Optional[Any]=None
    usage_limit: Optional[Union[int, float]]=None
    usage_count: Union[int, float] = Field(...)
    valid_from_dt: str = Field(..., max_length=100)
    valid_until_dt: str = Field(..., max_length=100)
    is_active: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutVehicleCategoriesId(BaseModel):
    id: str = Field(..., max_length=100)
    name: str = Field(..., max_length=50)
    description: Optional[str]=None
    base_fare: Any = Field(...)
    per_km_rate: Any = Field(...)
    per_min_rate: Any = Field(...)
    carbon_footprint_grams_per_km: Optional[Any]=None
    icon_url: Optional[str]=None
    is_active: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutDriverLocationsId(BaseModel):
    id: str = Field(..., max_length=100)
    profile_id: Union[int, float] = Field(...)
    lat: Any = Field(...)
    lng: Any = Field(...)
    heading: Optional[Any]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutWalletTransactionsId(BaseModel):
    id: str = Field(..., max_length=100)
    profile_id: Union[int, float] = Field(...)
    amount: Any = Field(...)
    transaction_type: str = Field(..., max_length=30)
    reference_id: Optional[Union[int, float]]=None
    description: Optional[str]=None
    balance_after: Any = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostFareNegotiations(BaseModel):
    ride_id: Union[int, float] = Field(...)
    offered_by_profile_id: Union[int, float] = Field(...)
    offer_amount: Any = Field(...)
    note: Optional[str]=None
    status: str = Field(..., max_length=20)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutFareNegotiationsId(BaseModel):
    id: str = Field(..., max_length=100)
    ride_id: Union[int, float] = Field(...)
    offered_by_profile_id: Union[int, float] = Field(...)
    offer_amount: Any = Field(...)
    note: Optional[str]=None
    status: str = Field(..., max_length=20)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutRidesId(BaseModel):
    id: str = Field(..., max_length=100)
    rider_id: Union[int, float] = Field(...)
    driver_id: Optional[Union[int, float]]=None
    vehicle_category_id: Optional[Union[int, float]]=None
    pickup_lat: Any = Field(...)
    pickup_lng: Any = Field(...)
    pickup_address: str = Field(..., max_length=100)
    drop_lat: Any = Field(...)
    drop_lng: Any = Field(...)
    drop_address: str = Field(..., max_length=100)
    vehicle_type: str = Field(..., max_length=20)
    fare_offered: Optional[Any]=None
    fare_final: Optional[Any]=None
    fare_mode: str = Field(..., max_length=20)
    estimated_distance_km: Optional[Any]=None
    estimated_duration_min: Optional[Union[int, float]]=None
    surge_multiplier: Optional[Any]=None
    status: str = Field(..., max_length=20)
    otp: Optional[str]=None
    is_sos_triggered: Union[int, float] = Field(...)
    live_share_token: Optional[str]=None
    created_at_dt: Optional[str]=None
    accepted_at_dt: Optional[str]=None
    started_at_dt: Optional[str]=None
    completed_at_dt: Optional[str]=None
    cancelled_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutOtpVerificationsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    phone_number: str = Field(..., max_length=20)
    otp_code: str = Field(..., max_length=10)
    is_used: Union[int, float] = Field(...)
    expires_at_dt: str = Field(..., max_length=100)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostReferrals(BaseModel):
    referrer_profile_id: Union[int, float] = Field(...)
    referred_profile_id: Union[int, float] = Field(...)
    bonus_credited: Any = Field(...)
    is_bonus_paid: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutReferralsId(BaseModel):
    id: str = Field(..., max_length=100)
    referrer_profile_id: Union[int, float] = Field(...)
    referred_profile_id: Union[int, float] = Field(...)
    bonus_credited: Any = Field(...)
    is_bonus_paid: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostSurgeZones(BaseModel):
    zone_name: str = Field(..., max_length=100)
    center_lat: Any = Field(...)
    center_lng: Any = Field(...)
    radius_km: Any = Field(...)
    multiplier: Any = Field(...)
    is_active: Union[int, float] = Field(...)
    valid_from_dt: str = Field(..., max_length=100)
    valid_until_dt: str = Field(..., max_length=100)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutSurgeZonesId(BaseModel):
    id: str = Field(..., max_length=100)
    zone_name: str = Field(..., max_length=100)
    center_lat: Any = Field(...)
    center_lng: Any = Field(...)
    radius_km: Any = Field(...)
    multiplier: Any = Field(...)
    is_active: Union[int, float] = Field(...)
    valid_from_dt: str = Field(..., max_length=100)
    valid_until_dt: str = Field(..., max_length=100)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetRidesIdQueryParams(BaseModel):
    """Query parameter validation for get_rides_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetOtpVerificationsIdQueryParams(BaseModel):
    """Query parameter validation for get_otp_verifications_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSosEventsIdQueryParams(BaseModel):
    """Query parameter validation for get_sos_events_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSosEventsIdQueryParams(BaseModel):
    """Query parameter validation for delete_sos_events_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRatingsIdQueryParams(BaseModel):
    """Query parameter validation for get_ratings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRatingsIdQueryParams(BaseModel):
    """Query parameter validation for delete_ratings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetWalletTransactionsIdQueryParams(BaseModel):
    """Query parameter validation for get_wallet_transactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetVehicleCategoriesIdQueryParams(BaseModel):
    """Query parameter validation for get_vehicle_categories_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPromoCodesIdQueryParams(BaseModel):
    """Query parameter validation for get_promo_codes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetDriverLocationsIdQueryParams(BaseModel):
    """Query parameter validation for get_driver_locations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSavedLocationsIdQueryParams(BaseModel):
    """Query parameter validation for get_saved_locations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSavedLocationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_saved_locations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetDriverVehiclesIdQueryParams(BaseModel):
    """Query parameter validation for get_driver_vehicles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteDriverVehiclesIdQueryParams(BaseModel):
    """Query parameter validation for delete_driver_vehicles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPaymentsIdQueryParams(BaseModel):
    """Query parameter validation for get_payments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePaymentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_payments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetEmergencyContactsIdQueryParams(BaseModel):
    """Query parameter validation for get_emergency_contacts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteEmergencyContactsIdQueryParams(BaseModel):
    """Query parameter validation for delete_emergency_contacts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePromoCodesIdQueryParams(BaseModel):
    """Query parameter validation for delete_promo_codes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteDriverLocationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_driver_locations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetFareNegotiationsIdQueryParams(BaseModel):
    """Query parameter validation for get_fare_negotiations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteFareNegotiationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_fare_negotiations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRidesIdQueryParams(BaseModel):
    """Query parameter validation for delete_rides_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteWalletTransactionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_wallet_transactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteOtpVerificationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_otp_verifications_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteVehicleCategoriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_vehicle_categories_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetReferralsIdQueryParams(BaseModel):
    """Query parameter validation for get_referrals_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteReferralsIdQueryParams(BaseModel):
    """Query parameter validation for delete_referrals_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSurgeZonesIdQueryParams(BaseModel):
    """Query parameter validation for get_surge_zones_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSurgeZonesIdQueryParams(BaseModel):
    """Query parameter validation for delete_surge_zones_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
