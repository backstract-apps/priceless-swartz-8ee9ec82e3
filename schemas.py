from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    business_name: Optional[str]=None
    phone_number: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    business_name: Optional[str]=None
    phone_number: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Customers(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    phone_number: Optional[str]=None
    outstanding_balance: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadCustomers(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    phone_number: Optional[str]=None
    outstanding_balance: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Transactions(BaseModel):
    customer_id: Optional[Union[int, float]]=None
    type: Optional[str]=None
    amount: Optional[float]=None
    transaction_date_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadTransactions(BaseModel):
    customer_id: Optional[Union[int, float]]=None
    type: Optional[str]=None
    amount: Optional[float]=None
    transaction_date_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    business_name: Optional[str]=None
    phone_number: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostCustomers(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    phone_number: Optional[str]=None
    outstanding_balance: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCustomersId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    phone_number: Optional[str]=None
    outstanding_balance: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostTransactions(BaseModel):
    customer_id: Optional[Union[int, float]]=None
    type: Optional[str]=None
    amount: Optional[Any]=None
    transaction_date_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    business_name: Optional[str]=None
    phone_number: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    business_name: str = Field(..., max_length=100)
    phone_number: str = Field(..., max_length=100)
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PutTransactionsId(BaseModel):
    id: int = Field(...)
    customer_id: Optional[int]=None
    type: Optional[str]=None
    amount: Optional[Any]=None
    transaction_date_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCustomersIdQueryParams(BaseModel):
    """Query parameter validation for get_customers_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTransactionsIdQueryParams(BaseModel):
    """Query parameter validation for get_transactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCustomersIdQueryParams(BaseModel):
    """Query parameter validation for delete_customers_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTransactionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_transactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
