-- MySQL 8+ schema for BURTGEL-2026.
-- Apply to a new/empty database. Review migration needs before applying to an existing database.

CREATE TABLE products (
  id BIGINT PRIMARY KEY AUTO_INCREMENT,
  sku VARCHAR(64) NOT NULL UNIQUE,
  name VARCHAR(255) NOT NULL
);

CREATE TABLE warehouses (
  id BIGINT PRIMARY KEY AUTO_INCREMENT,
  name VARCHAR(255) NOT NULL UNIQUE
);

CREATE TABLE balances (
  warehouse_id BIGINT NOT NULL,
  product_id BIGINT NOT NULL,
  quantity DECIMAL(14, 3) NOT NULL DEFAULT 0,
  PRIMARY KEY (warehouse_id, product_id),
  CONSTRAINT fk_balances_warehouse
    FOREIGN KEY (warehouse_id) REFERENCES warehouses(id),
  CONSTRAINT fk_balances_product
    FOREIGN KEY (product_id) REFERENCES products(id),
  CONSTRAINT chk_balances_nonnegative CHECK (quantity >= 0)
);

CREATE TABLE documents (
  id BIGINT PRIMARY KEY AUTO_INCREMENT,
  document_type ENUM('receipt', 'issue') NOT NULL,
  status ENUM('draft', 'posted', 'cancelled') NOT NULL DEFAULT 'draft',
  created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE document_lines (
  id BIGINT PRIMARY KEY AUTO_INCREMENT,
  document_id BIGINT NOT NULL,
  product_id BIGINT NOT NULL,
  warehouse_id BIGINT NOT NULL,
  quantity DECIMAL(14, 3) NOT NULL,
  unit_price DECIMAL(14, 2) NULL,
  CONSTRAINT fk_lines_document
    FOREIGN KEY (document_id) REFERENCES documents(id),
  CONSTRAINT fk_lines_product
    FOREIGN KEY (product_id) REFERENCES products(id),
  CONSTRAINT fk_lines_warehouse
    FOREIGN KEY (warehouse_id) REFERENCES warehouses(id),
  CONSTRAINT chk_document_line_quantity CHECK (quantity > 0)
);

CREATE TABLE stock_movements (
  id BIGINT PRIMARY KEY AUTO_INCREMENT,
  document_id BIGINT NOT NULL,
  product_id BIGINT NOT NULL,
  warehouse_id BIGINT NOT NULL,
  quantity_delta DECIMAL(14, 3) NOT NULL,
  created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
  CONSTRAINT fk_movements_document
    FOREIGN KEY (document_id) REFERENCES documents(id),
  CONSTRAINT fk_movements_product
    FOREIGN KEY (product_id) REFERENCES products(id),
  CONSTRAINT fk_movements_warehouse
    FOREIGN KEY (warehouse_id) REFERENCES warehouses(id),
  CONSTRAINT chk_movement_nonzero CHECK (quantity_delta <> 0)
);

-- Business rules:
-- 1. Draft documents do not change balances.
-- 2. Posting a document updates balances and inserts stock_movements in one transaction.
-- 3. Receipt quantity_delta is positive; issue quantity_delta is negative.
-- 4. A posted document cannot be posted again.
-- 5. balances uses (warehouse_id, product_id) as a composite primary key.
