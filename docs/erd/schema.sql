-- MySQL 8+ schema. Keep column types and constraints aligned with backend/app.py.
-- Apply to a new/empty database; use a migration for existing installations.

CREATE TABLE products (
  id INT PRIMARY KEY AUTO_INCREMENT,
  sku VARCHAR(64) NOT NULL UNIQUE,
  name VARCHAR(255) NOT NULL
);

CREATE TABLE warehouses (
  id INT PRIMARY KEY AUTO_INCREMENT,
  name VARCHAR(255) NOT NULL UNIQUE
);

CREATE TABLE balances (
  warehouse_id INT NOT NULL,
  product_id INT NOT NULL,
  quantity DECIMAL(14, 3) NOT NULL DEFAULT 0,
  PRIMARY KEY (warehouse_id, product_id),
  CONSTRAINT fk_balances_warehouse FOREIGN KEY (warehouse_id) REFERENCES warehouses(id),
  CONSTRAINT fk_balances_product FOREIGN KEY (product_id) REFERENCES products(id),
  CONSTRAINT chk_balances_nonnegative CHECK (quantity >= 0)
);

CREATE TABLE documents (
  id INT PRIMARY KEY AUTO_INCREMENT,
  document_type ENUM('receipt', 'issue') NOT NULL,
  status ENUM('draft', 'posted', 'reversed', 'cancelled') NOT NULL DEFAULT 'draft',
  created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE document_lines (
  id INT PRIMARY KEY AUTO_INCREMENT,
  document_id INT NOT NULL,
  product_id INT NOT NULL,
  warehouse_id INT NOT NULL,
  quantity DECIMAL(14, 3) NOT NULL,
  unit_price DECIMAL(14, 2) NULL,
  CONSTRAINT fk_lines_document FOREIGN KEY (document_id) REFERENCES documents(id),
  CONSTRAINT fk_lines_product FOREIGN KEY (product_id) REFERENCES products(id),
  CONSTRAINT fk_lines_warehouse FOREIGN KEY (warehouse_id) REFERENCES warehouses(id),
  CONSTRAINT chk_document_line_quantity CHECK (quantity > 0),
  CONSTRAINT chk_document_line_unit_price CHECK (unit_price IS NULL OR unit_price >= 0)
);

CREATE TABLE stock_movements (
  id INT PRIMARY KEY AUTO_INCREMENT,
  document_id INT NOT NULL,
  product_id INT NOT NULL,
  warehouse_id INT NOT NULL,
  quantity_delta DECIMAL(14, 3) NOT NULL,
  created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  CONSTRAINT fk_movements_document FOREIGN KEY (document_id) REFERENCES documents(id),
  CONSTRAINT fk_movements_product FOREIGN KEY (product_id) REFERENCES products(id),
  CONSTRAINT fk_movements_warehouse FOREIGN KEY (warehouse_id) REFERENCES warehouses(id),
  CONSTRAINT chk_movement_nonzero CHECK (quantity_delta <> 0)
);

-- Rules:
-- draft -> posted: apply stock movements and balances in one transaction.
-- draft -> cancelled: cancel without affecting stock.
-- posted -> reversed: record inverse stock movements in one transaction.
-- reversed/cancelled documents cannot be posted or reversed again.
-- Balance identity is (warehouse_id, product_id).
