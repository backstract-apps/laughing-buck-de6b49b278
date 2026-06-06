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


async def get_promotions(
    request: Request,
    db: Session,
):

    query = db.query(models.Promotions)

    promotions_all = query.all()
    promotions_all = (
        [new_data.to_dict() for new_data in promotions_all]
        if promotions_all
        else promotions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"promotions_all": promotions_all},
    }
    return res


async def get_reviews(
    request: Request,
    db: Session,
):

    query = db.query(models.Reviews)

    reviews_all = query.all()
    reviews_all = (
        [new_data.to_dict() for new_data in reviews_all] if reviews_all else reviews_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reviews_all": reviews_all},
    }
    return res


async def get_orders(
    request: Request,
    db: Session,
):

    query = db.query(models.Orders)

    orders_all = query.all()
    orders_all = (
        [new_data.to_dict() for new_data in orders_all] if orders_all else orders_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"orders_all": orders_all},
    }
    return res


async def get_promotion_products(
    request: Request,
    db: Session,
):

    query = db.query(models.PromotionProducts)

    promotion_products_all = query.all()
    promotion_products_all = (
        [new_data.to_dict() for new_data in promotion_products_all]
        if promotion_products_all
        else promotion_products_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"promotion_products_all": promotion_products_all},
    }
    return res


async def get_seller_profiles(
    request: Request,
    db: Session,
):

    query = db.query(models.SellerProfiles)

    seller_profiles_all = query.all()
    seller_profiles_all = (
        [new_data.to_dict() for new_data in seller_profiles_all]
        if seller_profiles_all
        else seller_profiles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"seller_profiles_all": seller_profiles_all},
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


async def get_delivery_addresses(
    request: Request,
    db: Session,
):

    query = db.query(models.DeliveryAddresses)

    delivery_addresses_all = query.all()
    delivery_addresses_all = (
        [new_data.to_dict() for new_data in delivery_addresses_all]
        if delivery_addresses_all
        else delivery_addresses_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"delivery_addresses_all": delivery_addresses_all},
    }
    return res


async def get_categories(
    request: Request,
    db: Session,
):

    query = db.query(models.Categories)

    categories_all = query.all()
    categories_all = (
        [new_data.to_dict() for new_data in categories_all]
        if categories_all
        else categories_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_all": categories_all},
    }
    return res


async def get_promotion_products_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.PromotionProducts)
    query = query.filter(and_(models.PromotionProducts.id == id))

    promotion_products_one = query.first()

    promotion_products_one = (
        (
            promotion_products_one.to_dict()
            if hasattr(promotion_products_one, "to_dict")
            else vars(promotion_products_one)
        )
        if promotion_products_one
        else promotion_products_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"promotion_products_one": promotion_products_one},
    }
    return res


async def post_promotion_products(
    request: Request,
    db: Session,
    raw_data: schemas.PostPromotionProducts,
):
    promotion_id: Union[int, float] = raw_data.promotion_id
    product_id: Union[int, float] = raw_data.product_id

    record_to_be_added = {"product_id": product_id, "promotion_id": promotion_id}
    new_promotion_products = models.PromotionProducts(**record_to_be_added)
    db.add(new_promotion_products)
    db.commit()
    db.refresh(new_promotion_products)
    promotion_products_inserted_record = new_promotion_products.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "promotion_products_inserted_record": promotion_products_inserted_record
        },
    }
    return res


async def put_promotion_products_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutPromotionProductsId,
):
    id: str = raw_data.id
    promotion_id: Union[int, float] = raw_data.promotion_id
    product_id: Union[int, float] = raw_data.product_id

    query = db.query(models.PromotionProducts)
    query = query.filter(and_(models.PromotionProducts.id == id))
    promotion_products_edited_record = query.first()

    if promotion_products_edited_record:
        for key, value in {
            "id": id,
            "product_id": product_id,
            "promotion_id": promotion_id,
        }.items():
            setattr(promotion_products_edited_record, key, value)

        db.commit()

        db.refresh(promotion_products_edited_record)

        promotion_products_edited_record = (
            promotion_products_edited_record.to_dict()
            if hasattr(promotion_products_edited_record, "to_dict")
            else vars(promotion_products_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"promotion_products_edited_record": promotion_products_edited_record},
    }
    return res


async def get_product_images(
    request: Request,
    db: Session,
):

    query = db.query(models.ProductImages)

    product_images_all = query.all()
    product_images_all = (
        [new_data.to_dict() for new_data in product_images_all]
        if product_images_all
        else product_images_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"product_images_all": product_images_all},
    }
    return res


async def get_product_images_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.ProductImages)
    query = query.filter(and_(models.ProductImages.id == id))

    product_images_one = query.first()

    product_images_one = (
        (
            product_images_one.to_dict()
            if hasattr(product_images_one, "to_dict")
            else vars(product_images_one)
        )
        if product_images_one
        else product_images_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"product_images_one": product_images_one},
    }
    return res


async def post_product_images(
    request: Request,
    db: Session,
    raw_data: schemas.PostProductImages,
):
    product_id: Union[int, float] = raw_data.product_id
    image_url: str = raw_data.image_url
    sort_order: Union[int, float] = raw_data.sort_order
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "image_url": image_url,
        "product_id": product_id,
        "sort_order": sort_order,
        "created_at_dt": created_at_dt,
    }
    new_product_images = models.ProductImages(**record_to_be_added)
    db.add(new_product_images)
    db.commit()
    db.refresh(new_product_images)
    product_images_inserted_record = new_product_images.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"product_images_inserted_record": product_images_inserted_record},
    }
    return res


async def put_product_images_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutProductImagesId,
):
    id: str = raw_data.id
    product_id: Union[int, float] = raw_data.product_id
    image_url: str = raw_data.image_url
    sort_order: Union[int, float] = raw_data.sort_order
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.ProductImages)
    query = query.filter(and_(models.ProductImages.id == id))
    product_images_edited_record = query.first()

    if product_images_edited_record:
        for key, value in {
            "id": id,
            "image_url": image_url,
            "product_id": product_id,
            "sort_order": sort_order,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(product_images_edited_record, key, value)

        db.commit()

        db.refresh(product_images_edited_record)

        product_images_edited_record = (
            product_images_edited_record.to_dict()
            if hasattr(product_images_edited_record, "to_dict")
            else vars(product_images_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"product_images_edited_record": product_images_edited_record},
    }
    return res


async def delete_products_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Products)
    query = query.filter(and_(models.Products.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        products_deleted = record_to_delete.to_dict()
    else:
        products_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_deleted": products_deleted},
    }
    return res


async def get_products(
    request: Request,
    db: Session,
):

    query = db.query(models.Products)

    products_all = query.all()
    products_all = (
        [new_data.to_dict() for new_data in products_all]
        if products_all
        else products_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_all": products_all},
    }
    return res


async def get_products_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Products)
    query = query.filter(and_(models.Products.id == id))

    products_one = query.first()

    products_one = (
        (
            products_one.to_dict()
            if hasattr(products_one, "to_dict")
            else vars(products_one)
        )
        if products_one
        else products_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_one": products_one},
    }
    return res


async def post_products(
    request: Request,
    db: Session,
    raw_data: schemas.PostProducts,
):
    seller_id: Union[int, float] = raw_data.seller_id
    category_id: Union[int, float] = raw_data.category_id
    name: str = raw_data.name
    description: str = raw_data.description
    price: float = raw_data.price
    bulk_price: float = raw_data.bulk_price
    stock_quantity: Union[int, float] = raw_data.stock_quantity
    unit: str = raw_data.unit
    origin_region: str = raw_data.origin_region
    certification: str = raw_data.certification
    harvest_date: str = convert_to_datetime(raw_data.harvest_date)
    is_active: Union[int, float] = raw_data.is_active
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "name": name,
        "unit": unit,
        "price": price,
        "is_active": is_active,
        "seller_id": seller_id,
        "bulk_price": bulk_price,
        "category_id": category_id,
        "description": description,
        "harvest_date": harvest_date,
        "certification": certification,
        "created_at_dt": created_at_dt,
        "origin_region": origin_region,
        "updated_at_dt": updated_at_dt,
        "stock_quantity": stock_quantity,
    }
    new_products = models.Products(**record_to_be_added)
    db.add(new_products)
    db.commit()
    db.refresh(new_products)
    products_inserted_record = new_products.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_inserted_record": products_inserted_record},
    }
    return res


async def put_products_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutProductsId,
):
    id: str = raw_data.id
    seller_id: Union[int, float] = raw_data.seller_id
    category_id: Union[int, float] = raw_data.category_id
    name: str = raw_data.name
    description: str = raw_data.description
    price: float = raw_data.price
    bulk_price: float = raw_data.bulk_price
    stock_quantity: Union[int, float] = raw_data.stock_quantity
    unit: str = raw_data.unit
    origin_region: str = raw_data.origin_region
    certification: str = raw_data.certification
    harvest_date: str = convert_to_datetime(raw_data.harvest_date)
    is_active: Union[int, float] = raw_data.is_active
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.Products)
    query = query.filter(and_(models.Products.id == id))
    products_edited_record = query.first()

    if products_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "unit": unit,
            "price": price,
            "is_active": is_active,
            "seller_id": seller_id,
            "bulk_price": bulk_price,
            "category_id": category_id,
            "description": description,
            "harvest_date": harvest_date,
            "certification": certification,
            "created_at_dt": created_at_dt,
            "origin_region": origin_region,
            "updated_at_dt": updated_at_dt,
            "stock_quantity": stock_quantity,
        }.items():
            setattr(products_edited_record, key, value)

        db.commit()

        db.refresh(products_edited_record)

        products_edited_record = (
            products_edited_record.to_dict()
            if hasattr(products_edited_record, "to_dict")
            else vars(products_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_edited_record": products_edited_record},
    }
    return res


async def get_cart_items(
    request: Request,
    db: Session,
):

    query = db.query(models.CartItems)

    cart_items_all = query.all()
    cart_items_all = (
        [new_data.to_dict() for new_data in cart_items_all]
        if cart_items_all
        else cart_items_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"cart_items_all": cart_items_all},
    }
    return res


async def get_reviews_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Reviews)
    query = query.filter(and_(models.Reviews.id == id))

    reviews_one = query.first()

    reviews_one = (
        (
            reviews_one.to_dict()
            if hasattr(reviews_one, "to_dict")
            else vars(reviews_one)
        )
        if reviews_one
        else reviews_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reviews_one": reviews_one},
    }
    return res


async def post_reviews(
    request: Request,
    db: Session,
    raw_data: schemas.PostReviews,
):
    product_id: Union[int, float] = raw_data.product_id
    buyer_id: Union[int, float] = raw_data.buyer_id
    rating: Union[int, float] = raw_data.rating
    comment: str = raw_data.comment
    is_verified: Union[int, float] = raw_data.is_verified
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "rating": rating,
        "comment": comment,
        "buyer_id": buyer_id,
        "product_id": product_id,
        "is_verified": is_verified,
        "created_at_dt": created_at_dt,
        "updated_at_dt": updated_at_dt,
    }
    new_reviews = models.Reviews(**record_to_be_added)
    db.add(new_reviews)
    db.commit()
    db.refresh(new_reviews)
    reviews_inserted_record = new_reviews.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reviews_inserted_record": reviews_inserted_record},
    }
    return res


async def put_reviews_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutReviewsId,
):
    id: str = raw_data.id
    product_id: Union[int, float] = raw_data.product_id
    buyer_id: Union[int, float] = raw_data.buyer_id
    rating: Union[int, float] = raw_data.rating
    comment: str = raw_data.comment
    is_verified: Union[int, float] = raw_data.is_verified
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.Reviews)
    query = query.filter(and_(models.Reviews.id == id))
    reviews_edited_record = query.first()

    if reviews_edited_record:
        for key, value in {
            "id": id,
            "rating": rating,
            "comment": comment,
            "buyer_id": buyer_id,
            "product_id": product_id,
            "is_verified": is_verified,
            "created_at_dt": created_at_dt,
            "updated_at_dt": updated_at_dt,
        }.items():
            setattr(reviews_edited_record, key, value)

        db.commit()

        db.refresh(reviews_edited_record)

        reviews_edited_record = (
            reviews_edited_record.to_dict()
            if hasattr(reviews_edited_record, "to_dict")
            else vars(reviews_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reviews_edited_record": reviews_edited_record},
    }
    return res


async def delete_reviews_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Reviews)
    query = query.filter(and_(models.Reviews.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        reviews_deleted = record_to_delete.to_dict()
    else:
        reviews_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reviews_deleted": reviews_deleted},
    }
    return res


async def delete_product_images_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.ProductImages)
    query = query.filter(and_(models.ProductImages.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        product_images_deleted = record_to_delete.to_dict()
    else:
        product_images_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"product_images_deleted": product_images_deleted},
    }
    return res


async def get_cart_items_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.CartItems)
    query = query.filter(and_(models.CartItems.id == id))

    cart_items_one = query.first()

    cart_items_one = (
        (
            cart_items_one.to_dict()
            if hasattr(cart_items_one, "to_dict")
            else vars(cart_items_one)
        )
        if cart_items_one
        else cart_items_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"cart_items_one": cart_items_one},
    }
    return res


async def post_cart_items(
    request: Request,
    db: Session,
    raw_data: schemas.PostCartItems,
):
    buyer_id: Union[int, float] = raw_data.buyer_id
    product_id: Union[int, float] = raw_data.product_id
    quantity: Union[int, float] = raw_data.quantity
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "buyer_id": buyer_id,
        "quantity": quantity,
        "product_id": product_id,
        "created_at_dt": created_at_dt,
        "updated_at_dt": updated_at_dt,
    }
    new_cart_items = models.CartItems(**record_to_be_added)
    db.add(new_cart_items)
    db.commit()
    db.refresh(new_cart_items)
    cart_items_inserted_record = new_cart_items.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"cart_items_inserted_record": cart_items_inserted_record},
    }
    return res


async def put_cart_items_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutCartItemsId,
):
    id: str = raw_data.id
    buyer_id: Union[int, float] = raw_data.buyer_id
    product_id: Union[int, float] = raw_data.product_id
    quantity: Union[int, float] = raw_data.quantity
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.CartItems)
    query = query.filter(and_(models.CartItems.id == id))
    cart_items_edited_record = query.first()

    if cart_items_edited_record:
        for key, value in {
            "id": id,
            "buyer_id": buyer_id,
            "quantity": quantity,
            "product_id": product_id,
            "created_at_dt": created_at_dt,
            "updated_at_dt": updated_at_dt,
        }.items():
            setattr(cart_items_edited_record, key, value)

        db.commit()

        db.refresh(cart_items_edited_record)

        cart_items_edited_record = (
            cart_items_edited_record.to_dict()
            if hasattr(cart_items_edited_record, "to_dict")
            else vars(cart_items_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"cart_items_edited_record": cart_items_edited_record},
    }
    return res


async def get_delivery_addresses_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.DeliveryAddresses)
    query = query.filter(and_(models.DeliveryAddresses.id == id))

    delivery_addresses_one = query.first()

    delivery_addresses_one = (
        (
            delivery_addresses_one.to_dict()
            if hasattr(delivery_addresses_one, "to_dict")
            else vars(delivery_addresses_one)
        )
        if delivery_addresses_one
        else delivery_addresses_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"delivery_addresses_one": delivery_addresses_one},
    }
    return res


async def post_delivery_addresses(
    request: Request,
    db: Session,
    raw_data: schemas.PostDeliveryAddresses,
):
    user_id: Union[int, float] = raw_data.user_id
    label: str = raw_data.label
    address_line1: str = raw_data.address_line1
    address_line2: str = raw_data.address_line2
    city: str = raw_data.city
    state: str = raw_data.state
    postal_code: str = raw_data.postal_code
    country: str = raw_data.country
    is_default: Union[int, float] = raw_data.is_default
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "city": city,
        "label": label,
        "state": state,
        "country": country,
        "user_id": user_id,
        "is_default": is_default,
        "postal_code": postal_code,
        "address_line1": address_line1,
        "address_line2": address_line2,
        "created_at_dt": created_at_dt,
    }
    new_delivery_addresses = models.DeliveryAddresses(**record_to_be_added)
    db.add(new_delivery_addresses)
    db.commit()
    db.refresh(new_delivery_addresses)
    delivery_addresses_inserted_record = new_delivery_addresses.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "delivery_addresses_inserted_record": delivery_addresses_inserted_record
        },
    }
    return res


async def get_orders_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Orders)
    query = query.filter(and_(models.Orders.id == id))

    orders_one = query.first()

    orders_one = (
        (orders_one.to_dict() if hasattr(orders_one, "to_dict") else vars(orders_one))
        if orders_one
        else orders_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"orders_one": orders_one},
    }
    return res


async def post_orders(
    request: Request,
    db: Session,
    raw_data: schemas.PostOrders,
):
    buyer_id: Union[int, float] = raw_data.buyer_id
    status: str = raw_data.status
    total_amount: float = raw_data.total_amount
    delivery_address: str = raw_data.delivery_address
    payment_method: str = raw_data.payment_method
    payment_status: str = raw_data.payment_status
    estimated_delivery_dt: str = convert_to_datetime(raw_data.estimated_delivery_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "status": status,
        "buyer_id": buyer_id,
        "total_amount": total_amount,
        "created_at_dt": created_at_dt,
        "updated_at_dt": updated_at_dt,
        "payment_method": payment_method,
        "payment_status": payment_status,
        "delivery_address": delivery_address,
        "estimated_delivery_dt": estimated_delivery_dt,
    }
    new_orders = models.Orders(**record_to_be_added)
    db.add(new_orders)
    db.commit()
    db.refresh(new_orders)
    orders_inserted_record = new_orders.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"orders_inserted_record": orders_inserted_record},
    }
    return res


async def put_orders_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutOrdersId,
):
    id: str = raw_data.id
    buyer_id: Union[int, float] = raw_data.buyer_id
    status: str = raw_data.status
    total_amount: float = raw_data.total_amount
    delivery_address: str = raw_data.delivery_address
    payment_method: str = raw_data.payment_method
    payment_status: str = raw_data.payment_status
    estimated_delivery_dt: str = convert_to_datetime(raw_data.estimated_delivery_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.Orders)
    query = query.filter(and_(models.Orders.id == id))
    orders_edited_record = query.first()

    if orders_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "buyer_id": buyer_id,
            "total_amount": total_amount,
            "created_at_dt": created_at_dt,
            "updated_at_dt": updated_at_dt,
            "payment_method": payment_method,
            "payment_status": payment_status,
            "delivery_address": delivery_address,
            "estimated_delivery_dt": estimated_delivery_dt,
        }.items():
            setattr(orders_edited_record, key, value)

        db.commit()

        db.refresh(orders_edited_record)

        orders_edited_record = (
            orders_edited_record.to_dict()
            if hasattr(orders_edited_record, "to_dict")
            else vars(orders_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"orders_edited_record": orders_edited_record},
    }
    return res


async def delete_orders_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Orders)
    query = query.filter(and_(models.Orders.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        orders_deleted = record_to_delete.to_dict()
    else:
        orders_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"orders_deleted": orders_deleted},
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

    secret_key = """bljtNbRrKawVeYOGpntygosX_6iVZRgilxHAuYyo5ug="""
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


async def put_delivery_addresses_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutDeliveryAddressesId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    label: str = raw_data.label
    address_line1: str = raw_data.address_line1
    address_line2: str = raw_data.address_line2
    city: str = raw_data.city
    state: str = raw_data.state
    postal_code: str = raw_data.postal_code
    country: str = raw_data.country
    is_default: Union[int, float] = raw_data.is_default
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.DeliveryAddresses)
    query = query.filter(and_(models.DeliveryAddresses.id == id))
    delivery_addresses_edited_record = query.first()

    if delivery_addresses_edited_record:
        for key, value in {
            "id": id,
            "city": city,
            "label": label,
            "state": state,
            "country": country,
            "user_id": user_id,
            "is_default": is_default,
            "postal_code": postal_code,
            "address_line1": address_line1,
            "address_line2": address_line2,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(delivery_addresses_edited_record, key, value)

        db.commit()

        db.refresh(delivery_addresses_edited_record)

        delivery_addresses_edited_record = (
            delivery_addresses_edited_record.to_dict()
            if hasattr(delivery_addresses_edited_record, "to_dict")
            else vars(delivery_addresses_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"delivery_addresses_edited_record": delivery_addresses_edited_record},
    }
    return res


async def delete_cart_items_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.CartItems)
    query = query.filter(and_(models.CartItems.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        cart_items_deleted = record_to_delete.to_dict()
    else:
        cart_items_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"cart_items_deleted": cart_items_deleted},
    }
    return res


async def delete_delivery_addresses_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.DeliveryAddresses)
    query = query.filter(and_(models.DeliveryAddresses.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        delivery_addresses_deleted = record_to_delete.to_dict()
    else:
        delivery_addresses_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"delivery_addresses_deleted": delivery_addresses_deleted},
    }
    return res


async def get_categories_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Categories)
    query = query.filter(and_(models.Categories.id == id))

    categories_one = query.first()

    categories_one = (
        (
            categories_one.to_dict()
            if hasattr(categories_one, "to_dict")
            else vars(categories_one)
        )
        if categories_one
        else categories_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_one": categories_one},
    }
    return res


async def post_categories(
    request: Request,
    db: Session,
    raw_data: schemas.PostCategories,
):
    name: str = raw_data.name
    slug: str = raw_data.slug
    icon_url: str = raw_data.icon_url
    parent_category_id: Union[int, float] = raw_data.parent_category_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "slug": slug,
        "icon_url": icon_url,
        "created_at_dt": created_at_dt,
        "parent_category_id": parent_category_id,
    }
    new_categories = models.Categories(**record_to_be_added)
    db.add(new_categories)
    db.commit()
    db.refresh(new_categories)
    categories_inserted_record = new_categories.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_inserted_record": categories_inserted_record},
    }
    return res


async def put_categories_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutCategoriesId,
):
    id: str = raw_data.id
    name: str = raw_data.name
    slug: str = raw_data.slug
    icon_url: str = raw_data.icon_url
    parent_category_id: Union[int, float] = raw_data.parent_category_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Categories)
    query = query.filter(and_(models.Categories.id == id))
    categories_edited_record = query.first()

    if categories_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "slug": slug,
            "icon_url": icon_url,
            "created_at_dt": created_at_dt,
            "parent_category_id": parent_category_id,
        }.items():
            setattr(categories_edited_record, key, value)

        db.commit()

        db.refresh(categories_edited_record)

        categories_edited_record = (
            categories_edited_record.to_dict()
            if hasattr(categories_edited_record, "to_dict")
            else vars(categories_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_edited_record": categories_edited_record},
    }
    return res


async def delete_categories_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Categories)
    query = query.filter(and_(models.Categories.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        categories_deleted = record_to_delete.to_dict()
    else:
        categories_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_deleted": categories_deleted},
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
                    "Authorization": "Bearer v4.public.eyJlbWFpbF9pZCI6ICJwcmltb2Nob3dkaHVyeTFAZ21haWwuY29tIiwgInVzZXJfaWQiOiAiZDJlOTNkZTM5ZDAyNDliMDlkM2YyNzhmMDZkNDU4OGMiLCAib3JnX2lkIjogIk5BIiwgInN0YXRlIjogInNpZ251cCIsICJyb2xlX25hbWUiOiAiTkEiLCAicm9sZV9pZCI6ICJOQSIsICJwbGFuX2lkIjogIjExNCIsICJhY2NvdW50X3ZlcmlmaWVkIjogIjEiLCAiYWNjb3VudF9zdGF0dXMiOiAiMCIsICJ1c2VyX25hbWUiOiAicHJpbW9jaG93ZGh1cnkiLCAic2lnbnVwX3F1ZXN0aW9uIjogMCwgInRva2VuX2xpbWl0IjogbnVsbCwgInRva2VuX3R5cGUiOiAiYWNjZXNzIiwgImV4cCI6IDE3ODEzMjU4NTcsICJleHBpcnlfdGltZSI6IDE3ODEzMjU4NTd9rXt7sfQ3Grvygr8CQXdVKlvTm_xFlSB24PAkGDdx5UPHXSQQu0iPTJwl9pu8uldrbaTa4N4puaeCiBTIbrcTDw",
                    "Content-Type": "application/json",
                }

                res = await client.get(
                    "https://cc1fbde45ead-in-south-01.mayson.dev/sigma/api/v1/sso/auth/google/login?collection_id=coll_90c044a0b0ab498498fca3c87357ba1e",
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


async def get_seller_profiles_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.SellerProfiles)
    query = query.filter(and_(models.SellerProfiles.id == id))

    seller_profiles_one = query.first()

    seller_profiles_one = (
        (
            seller_profiles_one.to_dict()
            if hasattr(seller_profiles_one, "to_dict")
            else vars(seller_profiles_one)
        )
        if seller_profiles_one
        else seller_profiles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"seller_profiles_one": seller_profiles_one},
    }
    return res


async def post_seller_profiles(
    request: Request,
    db: Session,
    raw_data: schemas.PostSellerProfiles,
):
    user_id: Union[int, float] = raw_data.user_id
    store_name: str = raw_data.store_name
    store_description: str = raw_data.store_description
    region: str = raw_data.region
    logo_url: str = raw_data.logo_url
    is_approved: Union[int, float] = raw_data.is_approved
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "region": region,
        "user_id": user_id,
        "logo_url": logo_url,
        "store_name": store_name,
        "is_approved": is_approved,
        "created_at_dt": created_at_dt,
        "updated_at_dt": updated_at_dt,
        "store_description": store_description,
    }
    new_seller_profiles = models.SellerProfiles(**record_to_be_added)
    db.add(new_seller_profiles)
    db.commit()
    db.refresh(new_seller_profiles)
    seller_profiles_inserted_record = new_seller_profiles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"seller_profiles_inserted_record": seller_profiles_inserted_record},
    }
    return res


async def put_seller_profiles_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutSellerProfilesId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    store_name: str = raw_data.store_name
    store_description: str = raw_data.store_description
    region: str = raw_data.region
    logo_url: str = raw_data.logo_url
    is_approved: Union[int, float] = raw_data.is_approved
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.SellerProfiles)
    query = query.filter(and_(models.SellerProfiles.id == id))
    seller_profiles_edited_record = query.first()

    if seller_profiles_edited_record:
        for key, value in {
            "id": id,
            "region": region,
            "user_id": user_id,
            "logo_url": logo_url,
            "store_name": store_name,
            "is_approved": is_approved,
            "created_at_dt": created_at_dt,
            "updated_at_dt": updated_at_dt,
            "store_description": store_description,
        }.items():
            setattr(seller_profiles_edited_record, key, value)

        db.commit()

        db.refresh(seller_profiles_edited_record)

        seller_profiles_edited_record = (
            seller_profiles_edited_record.to_dict()
            if hasattr(seller_profiles_edited_record, "to_dict")
            else vars(seller_profiles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"seller_profiles_edited_record": seller_profiles_edited_record},
    }
    return res


async def delete_seller_profiles_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.SellerProfiles)
    query = query.filter(and_(models.SellerProfiles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        seller_profiles_deleted = record_to_delete.to_dict()
    else:
        seller_profiles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"seller_profiles_deleted": seller_profiles_deleted},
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

    secret_key = """bljtNbRrKawVeYOGpntygosX_6iVZRgilxHAuYyo5ug="""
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


async def get_promotions_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Promotions)
    query = query.filter(and_(models.Promotions.id == id))

    promotions_one = query.first()

    promotions_one = (
        (
            promotions_one.to_dict()
            if hasattr(promotions_one, "to_dict")
            else vars(promotions_one)
        )
        if promotions_one
        else promotions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"promotions_one": promotions_one},
    }
    return res


async def post_promotions(
    request: Request,
    db: Session,
    raw_data: schemas.PostPromotions,
):
    seller_id: Union[int, float] = raw_data.seller_id
    code: str = raw_data.code
    title: str = raw_data.title
    description: str = raw_data.description
    discount_type: str = raw_data.discount_type
    discount_value: float = raw_data.discount_value
    min_order_amount: float = raw_data.min_order_amount
    is_flash_sale: Union[int, float] = raw_data.is_flash_sale
    starts_at_dt: str = convert_to_datetime(raw_data.starts_at_dt)
    ends_at_dt: str = convert_to_datetime(raw_data.ends_at_dt)
    is_active: Union[int, float] = raw_data.is_active
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "code": code,
        "title": title,
        "is_active": is_active,
        "seller_id": seller_id,
        "ends_at_dt": ends_at_dt,
        "description": description,
        "starts_at_dt": starts_at_dt,
        "created_at_dt": created_at_dt,
        "discount_type": discount_type,
        "is_flash_sale": is_flash_sale,
        "updated_at_dt": updated_at_dt,
        "discount_value": discount_value,
        "min_order_amount": min_order_amount,
    }
    new_promotions = models.Promotions(**record_to_be_added)
    db.add(new_promotions)
    db.commit()
    db.refresh(new_promotions)
    promotions_inserted_record = new_promotions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"promotions_inserted_record": promotions_inserted_record},
    }
    return res


async def put_promotions_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutPromotionsId,
):
    id: str = raw_data.id
    seller_id: Union[int, float] = raw_data.seller_id
    code: str = raw_data.code
    title: str = raw_data.title
    description: str = raw_data.description
    discount_type: str = raw_data.discount_type
    discount_value: float = raw_data.discount_value
    min_order_amount: float = raw_data.min_order_amount
    is_flash_sale: Union[int, float] = raw_data.is_flash_sale
    starts_at_dt: str = convert_to_datetime(raw_data.starts_at_dt)
    ends_at_dt: str = convert_to_datetime(raw_data.ends_at_dt)
    is_active: Union[int, float] = raw_data.is_active
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.Promotions)
    query = query.filter(and_(models.Promotions.id == id))
    promotions_edited_record = query.first()

    if promotions_edited_record:
        for key, value in {
            "id": id,
            "code": code,
            "title": title,
            "is_active": is_active,
            "seller_id": seller_id,
            "ends_at_dt": ends_at_dt,
            "description": description,
            "starts_at_dt": starts_at_dt,
            "created_at_dt": created_at_dt,
            "discount_type": discount_type,
            "is_flash_sale": is_flash_sale,
            "updated_at_dt": updated_at_dt,
            "discount_value": discount_value,
            "min_order_amount": min_order_amount,
        }.items():
            setattr(promotions_edited_record, key, value)

        db.commit()

        db.refresh(promotions_edited_record)

        promotions_edited_record = (
            promotions_edited_record.to_dict()
            if hasattr(promotions_edited_record, "to_dict")
            else vars(promotions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"promotions_edited_record": promotions_edited_record},
    }
    return res


async def delete_promotions_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Promotions)
    query = query.filter(and_(models.Promotions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        promotions_deleted = record_to_delete.to_dict()
    else:
        promotions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"promotions_deleted": promotions_deleted},
    }
    return res


async def get_platform_settings(
    request: Request,
    db: Session,
):

    query = db.query(models.PlatformSettings)

    platform_settings_all = query.all()
    platform_settings_all = (
        [new_data.to_dict() for new_data in platform_settings_all]
        if platform_settings_all
        else platform_settings_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"platform_settings_all": platform_settings_all},
    }
    return res


async def get_platform_settings_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.PlatformSettings)
    query = query.filter(and_(models.PlatformSettings.id == id))

    platform_settings_one = query.first()

    platform_settings_one = (
        (
            platform_settings_one.to_dict()
            if hasattr(platform_settings_one, "to_dict")
            else vars(platform_settings_one)
        )
        if platform_settings_one
        else platform_settings_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"platform_settings_one": platform_settings_one},
    }
    return res


async def post_platform_settings(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformSettings,
):
    setting_key: str = raw_data.setting_key
    setting_value: str = raw_data.setting_value
    description: str = raw_data.description
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "description": description,
        "setting_key": setting_key,
        "setting_value": setting_value,
        "updated_at_dt": updated_at_dt,
    }
    new_platform_settings = models.PlatformSettings(**record_to_be_added)
    db.add(new_platform_settings)
    db.commit()
    db.refresh(new_platform_settings)
    platform_settings_inserted_record = new_platform_settings.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "platform_settings_inserted_record": platform_settings_inserted_record
        },
    }
    return res


async def put_platform_settings_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutPlatformSettingsId,
):
    id: str = raw_data.id
    setting_key: str = raw_data.setting_key
    setting_value: str = raw_data.setting_value
    description: str = raw_data.description
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.PlatformSettings)
    query = query.filter(and_(models.PlatformSettings.id == id))
    platform_settings_edited_record = query.first()

    if platform_settings_edited_record:
        for key, value in {
            "id": id,
            "description": description,
            "setting_key": setting_key,
            "setting_value": setting_value,
            "updated_at_dt": updated_at_dt,
        }.items():
            setattr(platform_settings_edited_record, key, value)

        db.commit()

        db.refresh(platform_settings_edited_record)

        platform_settings_edited_record = (
            platform_settings_edited_record.to_dict()
            if hasattr(platform_settings_edited_record, "to_dict")
            else vars(platform_settings_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"platform_settings_edited_record": platform_settings_edited_record},
    }
    return res


async def delete_platform_settings_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.PlatformSettings)
    query = query.filter(and_(models.PlatformSettings.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        platform_settings_deleted = record_to_delete.to_dict()
    else:
        platform_settings_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"platform_settings_deleted": platform_settings_deleted},
    }
    return res


async def get_order_items(
    request: Request,
    db: Session,
):

    query = db.query(models.OrderItems)

    order_items_all = query.all()
    order_items_all = (
        [new_data.to_dict() for new_data in order_items_all]
        if order_items_all
        else order_items_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"order_items_all": order_items_all},
    }
    return res


async def get_order_items_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.OrderItems)
    query = query.filter(and_(models.OrderItems.id == id))

    order_items_one = query.first()

    order_items_one = (
        (
            order_items_one.to_dict()
            if hasattr(order_items_one, "to_dict")
            else vars(order_items_one)
        )
        if order_items_one
        else order_items_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"order_items_one": order_items_one},
    }
    return res


async def post_order_items(
    request: Request,
    db: Session,
    raw_data: schemas.PostOrderItems,
):
    order_id: Union[int, float] = raw_data.order_id
    product_id: Union[int, float] = raw_data.product_id
    quantity: Union[int, float] = raw_data.quantity
    unit_price: float = raw_data.unit_price
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "order_id": order_id,
        "quantity": quantity,
        "product_id": product_id,
        "unit_price": unit_price,
        "created_at_dt": created_at_dt,
    }
    new_order_items = models.OrderItems(**record_to_be_added)
    db.add(new_order_items)
    db.commit()
    db.refresh(new_order_items)
    order_items_inserted_record = new_order_items.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"order_items_inserted_record": order_items_inserted_record},
    }
    return res


async def put_order_items_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutOrderItemsId,
):
    id: str = raw_data.id
    order_id: Union[int, float] = raw_data.order_id
    product_id: Union[int, float] = raw_data.product_id
    quantity: Union[int, float] = raw_data.quantity
    unit_price: float = raw_data.unit_price
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.OrderItems)
    query = query.filter(and_(models.OrderItems.id == id))
    order_items_edited_record = query.first()

    if order_items_edited_record:
        for key, value in {
            "id": id,
            "order_id": order_id,
            "quantity": quantity,
            "product_id": product_id,
            "unit_price": unit_price,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(order_items_edited_record, key, value)

        db.commit()

        db.refresh(order_items_edited_record)

        order_items_edited_record = (
            order_items_edited_record.to_dict()
            if hasattr(order_items_edited_record, "to_dict")
            else vars(order_items_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"order_items_edited_record": order_items_edited_record},
    }
    return res


async def delete_order_items_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.OrderItems)
    query = query.filter(and_(models.OrderItems.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        order_items_deleted = record_to_delete.to_dict()
    else:
        order_items_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"order_items_deleted": order_items_deleted},
    }
    return res


async def delete_promotion_products_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.PromotionProducts)
    query = query.filter(and_(models.PromotionProducts.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        promotion_products_deleted = record_to_delete.to_dict()
    else:
        promotion_products_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"promotion_products_deleted": promotion_products_deleted},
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
            """bljtNbRrKawVeYOGpntygosX_6iVZRgilxHAuYyo5ug=""",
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
