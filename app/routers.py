from fastapi import APIRouter,Depends, HTTPException,Query,status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Address
from app.schemas import (
    AddressCreate,
    AddressResponse,
    AddressUpdate
)
from app.services import calculate_distance
from app.logger_config import logger

router = APIRouter(
    prefix="/addresses",
    tags=["Addresses"]
)


@router.post( "/",response_model=AddressResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new address",
    description="Creates and stores a new address with geographic coordinates."

)
def create_address(address: AddressCreate,db: Session = Depends(get_db)):
    db_address = Address(**address.model_dump())
    db.add(db_address)
    db.commit()
    db.refresh(db_address)
    logger.info(f"Address created with ID {db_address.id}")
    return db_address


@router.get("/",response_model=list[AddressResponse],
    summary="Get all addresses",
    description="Retrieves all saved addresses from the database."
)
def get_addresses(db: Session = Depends(get_db)):
    addresses = db.query(Address).all()
    return addresses


@router.get("/nearby",response_model=list[AddressResponse],
    summary="Get nearby addresses",
    description="Returns addresses located within the specified distance radius."
)
def get_nearby_addresses(
    latitude: float = Query(..., ge=-90, le=90),
    longitude: float = Query(..., ge=-180, le=180),
    distance_km: float = Query(..., gt=0),
    db: Session = Depends(get_db)
):
    addresses = db.query(Address).all()

    nearby_addresses = []

    for address in addresses:
        distance = calculate_distance(
            latitude,
            longitude,
            address.latitude,
            address.longitude
        )

        if distance <= distance_km:
            nearby_addresses.append(address)

    return nearby_addresses


@router.get(
    "/{address_id}",
    response_model=AddressResponse,
    summary="Get address by ID",
    description="Retrieves a single address using its unique ID."
)
def get_address(
    address_id: int,
    db: Session = Depends(get_db)
):
    address = db.query(Address).filter( Address.id == address_id).first()

    if not address:
        logger.warning(f"Address with ID {address_id} not found")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Address not found"
        )

    return address


@router.put("/{address_id}", response_model=AddressResponse,
    summary="Update address",
    description="Updates an existing address using its ID."
)
def update_address(
    address_id: int,
    updated_address: AddressUpdate,
    db: Session = Depends(get_db)
):
    address = db.query(Address).filter(
        Address.id == address_id
    ).first()

    if not address:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Address not found"
        )

    for key, value in updated_address.model_dump().items():
        setattr(address, key, value)

    db.commit()
    db.refresh(address)

    return address


@router.delete("/{address_id}",status_code=status.HTTP_200_OK,
    summary="Delete address",
    description="Deletes an address from the database using its ID."
)
def delete_address(
    address_id: int,
    db: Session = Depends(get_db)
):
    address = db.query(Address).filter(Address.id == address_id).first()

    if not address:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Address not found"
        )
    logger.info(f"Deleting address with ID {address_id}")
    db.delete(address)
    db.commit()

    return {"message": "Address deleted successfully"}