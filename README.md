# Garment Factory Production System

Production planning, quality control and shipment management
for garment manufacturing.

## Setup

```
pip install -r requirements.txt
```

## Usage

```
python main.py --help
```

### Examples

```bash
# add a buyer
python main.py order add-buyer --name "H&M" --code HM --country Sweden

# create an order
python main.py order create --po PO-2024-0891 --buyer HM --style ST-001

# run AQL inspection
python main.py qc inspect --order PO-2024-0891 --lot-size 5000 --aql 2.5

# record production output
python main.py production record --line L1 --order ORD-001 --date 2024-03-15 --output "45,52,48,55,50,47,53,49"

# generate costing sheet
python main.py report costing --style-id ST-001 --bom-id BOM-001 --qty 5000
```

## Project Structure

- `models/` — data structures
- `services/` — business logic
- `quality/` — QC and inspection
- `cutting/` — cutting room operations
- `analytics/` — production analytics
- `reports/` — report generation
- `cli/` — command line interface
- `storage/` — JSON file persistence
- `data/` — data files
