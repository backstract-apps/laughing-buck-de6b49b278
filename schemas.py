from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class CartItems(BaseModel):
    buyer_id: int
    product_id: int
    quantity: int
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadCartItems(BaseModel):
    buyer_id: int
    product_id: int
    quantity: int
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Categories(BaseModel):
    name: str
    slug: str
    icon_url: Optional[str]=None
    parent_category_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadCategories(BaseModel):
    name: str
    slug: str
    icon_url: Optional[str]=None
    parent_category_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class DeliveryAddresses(BaseModel):
    user_id: int
    label: Optional[str]=None
    address_line1: str
    address_line2: Optional[str]=None
    city: str
    state: str
    postal_code: str
    country: str
    is_default: int
    created_at_dt: Optional[Any]=None


class ReadDeliveryAddresses(BaseModel):
    user_id: int
    label: Optional[str]=None
    address_line1: str
    address_line2: Optional[str]=None
    city: str
    state: str
    postal_code: str
    country: str
    is_default: int
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class OrderItems(BaseModel):
    order_id: int
    product_id: int
    quantity: int
    unit_price: float
    created_at_dt: Optional[Any]=None


class ReadOrderItems(BaseModel):
    order_id: int
    product_id: int
    quantity: int
    unit_price: float
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Orders(BaseModel):
    buyer_id: int
    status: str
    total_amount: float
    delivery_address: str
    payment_method: str
    payment_status: str
    estimated_delivery_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadOrders(BaseModel):
    buyer_id: int
    status: str
    total_amount: float
    delivery_address: str
    payment_method: str
    payment_status: str
    estimated_delivery_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class PlatformSettings(BaseModel):
    setting_key: str
    setting_value: Optional[str]=None
    description: Optional[str]=None
    updated_at_dt: Optional[Any]=None


class ReadPlatformSettings(BaseModel):
    setting_key: str
    setting_value: Optional[str]=None
    description: Optional[str]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ProductImages(BaseModel):
    product_id: int
    image_url: str
    sort_order: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadProductImages(BaseModel):
    product_id: int
    image_url: str
    sort_order: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Products(BaseModel):
    seller_id: int
    category_id: int
    name: str
    description: Optional[str]=None
    price: float
    bulk_price: Optional[float]=None
    stock_quantity: int
    unit: str
    origin_region: Optional[str]=None
    certification: Optional[str]=None
    harvest_date: Optional[str]=None
    is_active: int
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadProducts(BaseModel):
    seller_id: int
    category_id: int
    name: str
    description: Optional[str]=None
    price: float
    bulk_price: Optional[float]=None
    stock_quantity: int
    unit: str
    origin_region: Optional[str]=None
    certification: Optional[str]=None
    harvest_date: Optional[str]=None
    is_active: int
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class PromotionProducts(BaseModel):
    promotion_id: int
    product_id: int


class ReadPromotionProducts(BaseModel):
    promotion_id: int
    product_id: int
    class Config:
        from_attributes = True


class Promotions(BaseModel):
    seller_id: int
    code: Optional[str]=None
    title: str
    description: Optional[str]=None
    discount_type: str
    discount_value: float
    min_order_amount: Optional[float]=None
    is_flash_sale: int
    starts_at_dt: Any
    ends_at_dt: Any
    is_active: int
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadPromotions(BaseModel):
    seller_id: int
    code: Optional[str]=None
    title: str
    description: Optional[str]=None
    discount_type: str
    discount_value: float
    min_order_amount: Optional[float]=None
    is_flash_sale: int
    starts_at_dt: Any
    ends_at_dt: Any
    is_active: int
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Reviews(BaseModel):
    product_id: int
    buyer_id: int
    rating: int
    comment: Optional[str]=None
    is_verified: int
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadReviews(BaseModel):
    product_id: int
    buyer_id: int
    rating: int
    comment: Optional[str]=None
    is_verified: int
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class SellerProfiles(BaseModel):
    user_id: int
    store_name: str
    store_description: Optional[str]=None
    region: Optional[str]=None
    logo_url: Optional[str]=None
    is_approved: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadSellerProfiles(BaseModel):
    user_id: int
    store_name: str
    store_description: Optional[str]=None
    region: Optional[str]=None
    logo_url: Optional[str]=None
    is_approved: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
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




class PostPromotionProducts(BaseModel):
    promotion_id: Union[int, float] = Field(...)
    product_id: Union[int, float] = Field(...)

    class Config:
        from_attributes = True



class PutPromotionProductsId(BaseModel):
    id: str = Field(..., max_length=100)
    promotion_id: Union[int, float] = Field(...)
    product_id: Union[int, float] = Field(...)

    class Config:
        from_attributes = True



class PostProductImages(BaseModel):
    product_id: Union[int, float] = Field(...)
    image_url: str = Field(..., max_length=500)
    sort_order: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProductImagesId(BaseModel):
    id: str = Field(..., max_length=100)
    product_id: Union[int, float] = Field(...)
    image_url: str = Field(..., max_length=500)
    sort_order: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProducts(BaseModel):
    seller_id: Union[int, float] = Field(...)
    category_id: Union[int, float] = Field(...)
    name: str = Field(..., max_length=255)
    description: Optional[str]=None
    price: Any = Field(...)
    bulk_price: Optional[Any]=None
    stock_quantity: Union[int, float] = Field(...)
    unit: str = Field(..., max_length=30)
    origin_region: Optional[str]=None
    certification: Optional[str]=None
    harvest_date: Optional[str]=None
    is_active: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProductsId(BaseModel):
    id: str = Field(..., max_length=100)
    seller_id: Union[int, float] = Field(...)
    category_id: Union[int, float] = Field(...)
    name: str = Field(..., max_length=255)
    description: Optional[str]=None
    price: Any = Field(...)
    bulk_price: Optional[Any]=None
    stock_quantity: Union[int, float] = Field(...)
    unit: str = Field(..., max_length=30)
    origin_region: Optional[str]=None
    certification: Optional[str]=None
    harvest_date: Optional[str]=None
    is_active: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostReviews(BaseModel):
    product_id: Union[int, float] = Field(...)
    buyer_id: Union[int, float] = Field(...)
    rating: Union[int, float] = Field(...)
    comment: Optional[str]=None
    is_verified: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutReviewsId(BaseModel):
    id: str = Field(..., max_length=100)
    product_id: Union[int, float] = Field(...)
    buyer_id: Union[int, float] = Field(...)
    rating: Union[int, float] = Field(...)
    comment: Optional[str]=None
    is_verified: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostCartItems(BaseModel):
    buyer_id: Union[int, float] = Field(...)
    product_id: Union[int, float] = Field(...)
    quantity: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCartItemsId(BaseModel):
    id: str = Field(..., max_length=100)
    buyer_id: Union[int, float] = Field(...)
    product_id: Union[int, float] = Field(...)
    quantity: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostDeliveryAddresses(BaseModel):
    user_id: Union[int, float] = Field(...)
    label: Optional[str]=None
    address_line1: str = Field(..., max_length=255)
    address_line2: Optional[str]=None
    city: str = Field(..., max_length=100)
    state: str = Field(..., max_length=100)
    postal_code: str = Field(..., max_length=20)
    country: str = Field(..., max_length=100)
    is_default: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostOrders(BaseModel):
    buyer_id: Union[int, float] = Field(...)
    status: str = Field(..., max_length=30)
    total_amount: Any = Field(...)
    delivery_address: str = Field(..., max_length=100)
    payment_method: str = Field(..., max_length=30)
    payment_status: str = Field(..., max_length=30)
    estimated_delivery_dt: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutOrdersId(BaseModel):
    id: str = Field(..., max_length=100)
    buyer_id: Union[int, float] = Field(...)
    status: str = Field(..., max_length=30)
    total_amount: Any = Field(...)
    delivery_address: str = Field(..., max_length=100)
    payment_method: str = Field(..., max_length=30)
    payment_status: str = Field(..., max_length=30)
    estimated_delivery_dt: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutDeliveryAddressesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    label: Optional[str]=None
    address_line1: str = Field(..., max_length=255)
    address_line2: Optional[str]=None
    city: str = Field(..., max_length=100)
    state: str = Field(..., max_length=100)
    postal_code: str = Field(..., max_length=20)
    country: str = Field(..., max_length=100)
    is_default: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostCategories(BaseModel):
    name: str = Field(..., max_length=100)
    slug: str = Field(..., max_length=100)
    icon_url: Optional[str]=None
    parent_category_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCategoriesId(BaseModel):
    id: str = Field(..., max_length=100)
    name: str = Field(..., max_length=100)
    slug: str = Field(..., max_length=100)
    icon_url: Optional[str]=None
    parent_category_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostSellerProfiles(BaseModel):
    user_id: Union[int, float] = Field(...)
    store_name: str = Field(..., max_length=255)
    store_description: Optional[str]=None
    region: Optional[str]=None
    logo_url: Optional[str]=None
    is_approved: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutSellerProfilesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    store_name: str = Field(..., max_length=255)
    store_description: Optional[str]=None
    region: Optional[str]=None
    logo_url: Optional[str]=None
    is_approved: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPromotions(BaseModel):
    seller_id: Union[int, float] = Field(...)
    code: Optional[str]=None
    title: str = Field(..., max_length=255)
    description: Optional[str]=None
    discount_type: str = Field(..., max_length=20)
    discount_value: Any = Field(...)
    min_order_amount: Optional[Any]=None
    is_flash_sale: Union[int, float] = Field(...)
    starts_at_dt: str = Field(..., max_length=100)
    ends_at_dt: str = Field(..., max_length=100)
    is_active: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPromotionsId(BaseModel):
    id: str = Field(..., max_length=100)
    seller_id: Union[int, float] = Field(...)
    code: Optional[str]=None
    title: str = Field(..., max_length=255)
    description: Optional[str]=None
    discount_type: str = Field(..., max_length=20)
    discount_value: Any = Field(...)
    min_order_amount: Optional[Any]=None
    is_flash_sale: Union[int, float] = Field(...)
    starts_at_dt: str = Field(..., max_length=100)
    ends_at_dt: str = Field(..., max_length=100)
    is_active: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformSettings(BaseModel):
    setting_key: str = Field(..., max_length=100)
    setting_value: Optional[str]=None
    description: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPlatformSettingsId(BaseModel):
    id: str = Field(..., max_length=100)
    setting_key: str = Field(..., max_length=100)
    setting_value: Optional[str]=None
    description: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostOrderItems(BaseModel):
    order_id: Union[int, float] = Field(...)
    product_id: Union[int, float] = Field(...)
    quantity: Union[int, float] = Field(...)
    unit_price: Any = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutOrderItemsId(BaseModel):
    id: str = Field(..., max_length=100)
    order_id: Union[int, float] = Field(...)
    product_id: Union[int, float] = Field(...)
    quantity: Union[int, float] = Field(...)
    unit_price: Any = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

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



# Query Parameter Validation Schemas

class GetPromotionProductsIdQueryParams(BaseModel):
    """Query parameter validation for get_promotion_products_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProductImagesIdQueryParams(BaseModel):
    """Query parameter validation for get_product_images_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProductsIdQueryParams(BaseModel):
    """Query parameter validation for delete_products_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProductsIdQueryParams(BaseModel):
    """Query parameter validation for get_products_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetReviewsIdQueryParams(BaseModel):
    """Query parameter validation for get_reviews_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteReviewsIdQueryParams(BaseModel):
    """Query parameter validation for delete_reviews_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProductImagesIdQueryParams(BaseModel):
    """Query parameter validation for delete_product_images_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCartItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_cart_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetDeliveryAddressesIdQueryParams(BaseModel):
    """Query parameter validation for get_delivery_addresses_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetOrdersIdQueryParams(BaseModel):
    """Query parameter validation for get_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteOrdersIdQueryParams(BaseModel):
    """Query parameter validation for delete_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCartItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_cart_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteDeliveryAddressesIdQueryParams(BaseModel):
    """Query parameter validation for delete_delivery_addresses_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCategoriesIdQueryParams(BaseModel):
    """Query parameter validation for get_categories_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCategoriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_categories_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSellerProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_seller_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSellerProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_seller_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPromotionsIdQueryParams(BaseModel):
    """Query parameter validation for get_promotions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePromotionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_promotions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPlatformSettingsIdQueryParams(BaseModel):
    """Query parameter validation for get_platform_settings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePlatformSettingsIdQueryParams(BaseModel):
    """Query parameter validation for delete_platform_settings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetOrderItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_order_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteOrderItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_order_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePromotionProductsIdQueryParams(BaseModel):
    """Query parameter validation for delete_promotion_products_id"""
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
