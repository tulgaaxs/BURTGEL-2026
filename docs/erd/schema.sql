-- G2 starter schema for L09-L10.
-- Review and adapt data types/business constraints before applying to a real database.

CREATE TABLE products (
  id BIGINT PRIMARY KEY AUTO_INCREMENT,
  sku VARCHAR(64) NOT NULL UNIQUE,
  name VARCHAR(255) NOT NULL
);

CREATE TABLE warehouses (
  id BIGINT PRIMARY KEY AUTO_INCREMENT,
  name VARCHAR(255) NOT NULL
);

CREATE TABLE balances (
  warehouse_id BIGINT NOT NULL,
  product_id BIGINT NOT NULL,
  quantity DECIMAL(14, 3) NOT NULL DEFAULT 0,
  PRIMARY KEY (warehouse_id, product_id),
  CONSTRAINT fk_balances_warehouse
    FOREIGN KEY (warehouse_id) REFERENCES warehouses(id),
  CONSTRAINT fk_balances_product
    FOREIGN KEY (product_id) REFERENCES products(id)
);

CREATE TABLE documents (
  id BIGINT PRIMARY KEY AUTO_INCREMENT,
  document_type VARCHAR(32) NOT NULL,
  status ENUM('draft', 'posted', 'cancelled') NOT NULL DEFAULT 'draft',
  created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE document_lines (
  id BIGINT PRIMARY KEY AUTO_INCREMENT,
  document_id BIGINT NOT NULL,
  product_id BIGINT NOT NULL,
  quantity DECIMAL(14, 3) NOT NULL,
  unit_price DECIMAL(14, 2) NULL,
  CONSTRAINT fk_lines_document
    FOREIGN KEY (document_id) REFERENCES documents(id),
  CONSTRAINT fk_lines_product
    FOREIGN KEY (product_id) REFERENCES products(id)
  -- Add UNIQUE(document_id, product_id) only if duplicate product lines are forbidden.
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
    FOREIGN KEY (warehouse_id) REFERENCES warehouses(id)
);

-- TODO: Define document type semantics, stock sign convention, non-negative stock policy,
-- transaction/idempotency rules, and whether document_lines may contain duplicate products.
