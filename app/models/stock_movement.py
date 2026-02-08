from sqlalchemy import Column, Integer, Float, ForeignKey, DateTime, String, Enum
from sqlalchemy.orm import relationship
from datetime import datetime
import enum
from app.database.config import Base

class MovementType(str, enum.Enum):
    ENTRADA = "entrada"          # Compra a proveedor
    SALIDA = "salida"            # Venta
    AJUSTE = "ajuste"            # Ajuste de inventario
    DEVOLUCION = "devolucion"    # Devolución de cliente

class StockMovement(Base):
    __tablename__ = "stock_movements"

    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, ForeignKey("products.id"), nullable=False)
    quantity = Column(Float, nullable=False)
    movement_type = Column(Enum(MovementType), nullable=False)
    supplier_id = Column(Integer, ForeignKey("suppliers.id"), nullable=True)  # Solo para entradas
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)  # Quién hizo el movimiento
    notes = Column(String(500), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, index=True)

    # Relaciones
    product = relationship("Product")
    supplier = relationship("Supplier")
    user = relationship("User")
