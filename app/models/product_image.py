from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Boolean
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database.config import Base

class ProductImage(Base):
    __tablename__ = "product_images"

    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, ForeignKey("products.id"), nullable=False)
    image_url = Column(String(500), nullable=False)
    alt_text = Column(String(255), nullable=True)  # Texto alternativo
    is_primary = Column(Boolean, default=False)  # Imagen principal del producto
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relaciones
    product = relationship("Product")
