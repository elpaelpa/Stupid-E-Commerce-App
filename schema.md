# E-Commerce Database Schema

```mermaid
erDiagram
    CATEGORY ||--o{ PRODUCT : contains
    VENDOR ||--o{ PRODUCT : sells
    PRODUCT ||--o{ INVENTORY : stocked_as
    WAREHOUSE ||--o{ INVENTORY : holds
    PRODUCT ||--o{ REVIEW : receives
    CATEGORY {
        int category_id PK
        varchar name UK
        text description
    }
    VENDOR {
        int vendor_id PK
        varchar name
        varchar email
        varchar phone
        varchar address
    }
    PRODUCT {
        int product_id PK
        varchar name
        text description
        decimal price
        int category_id FK
        int vendor_id FK
    }
    WAREHOUSE {
        int warehouse_id PK
        varchar name
        varchar address
        varchar city
        varchar state
        int capacity
    }
    INVENTORY {
        int product_id PK, FK
        int warehouse_id PK, FK
        int quantity
        datetime last_updated
    }
    REVIEW {
        int review_id PK
        int product_id FK
        varchar reviewer_name
        int rating
        text comment
        date review_date
    }
```

## Relationships and constraints

- Category to Product: one-to-many. Category names are unique.
- Vendor to Product: one-to-many. Each product has one vendor in this design.
- Product to Warehouse: many-to-many through Inventory. Its composite primary key prevents a duplicate product/warehouse pair.
- Product to Review: one-to-many. Review ratings must be between 1 and 5.
- Prices, inventory quantities and warehouse capacities cannot be negative. Foreign keys prevent orphan records.

Availability is calculated with `SUM(inventory.quantity)` and defaults to zero when a product has no inventory rows. Average rating is calculated with `AVG(review.rating)` and remains null when no reviews exist. Inventory and reviews are grouped independently before they are joined to the product, preventing double counting.

The six tables follow the original team design. Category and vendor foreign keys are required in the product table. The database uses separate tables for category, vendor, warehouse and reviews rather than repeating their information in product records.
