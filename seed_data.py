"""Seed initial test data into the database"""
import os
import uuid
from datetime import datetime, timedelta, date
from sqlalchemy.orm import Session

from database import SessionLocal, engine
from models import (
    Base, Company, Department, Location, Employee,
    Asset, AssetCategory, AssetType, AssetStatus,
    AssetAssignment, AssignmentStatus,
    User, MaintenanceRecord, MaintenanceType, Warranty,
    StockMovement, DisposalRecord, DepreciationSchedule
)

from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["pbkdf2_sha256", "bcrypt"], deprecated="auto")


def seed_database():
    """Populate database with initial test data"""
    db = SessionLocal()
    
    try:
        # ===== COMPANIES =====
        company = Company(
            name="TechCorp International",
            code="TC-2024-001",
            email="contact@techcorp.com",
            phone="+1-555-0100",
            website="https://techcorp.example.com",
            address="123 Tech Street",
            city="San Francisco",
            state="CA",
            country="USA",
            postal_code="94105",
            established_date=datetime.now() - timedelta(days=1825)
        )
        db.add(company)
        db.flush()
        company_id = company.id
        
        # ===== DEPARTMENTS =====
        it_dept = Department(
            name="IT Operations",
            code="IT-OPS",
            company_id=company_id,
            description="Information Technology department"
        )
        hr_dept = Department(
            name="Human Resources",
            code="HR",
            company_id=company_id,
            description="Human Resources department"
        )
        db.add_all([it_dept, hr_dept])
        db.flush()
        
        # ===== LOCATIONS =====
        hq_location = Location(
            name="Headquarters",
            code="HQ",
            company_id=company_id,
            address="123 Tech Street",
            city="San Francisco",
            state="CA",
            country="USA",
            postal_code="94105"
        )
        branch_location = Location(
            name="New York Office",
            code="NY",
            company_id=company_id,
            address="456 Finance Ave",
            city="New York",
            state="NY",
            country="USA",
            postal_code="10001"
        )
        db.add_all([hq_location, branch_location])
        db.flush()
        
        # ===== EMPLOYEES =====
        manager = Employee(
            company_id=company_id,
            employee_id=f"EMP-{uuid.uuid4().hex[:8].upper()}",
            first_name="John",
            last_name="Manager",
            email="john.manager@techcorp.com",
            phone="+1-555-0101",
            designation="IT Manager",
            department_id=it_dept.id,
            hire_date=datetime.now() - timedelta(days=730)
        )
        db.add(manager)
        db.flush()
        
        employee1 = Employee(
            company_id=company_id,
            employee_id=f"EMP-{uuid.uuid4().hex[:8].upper()}",
            first_name="Alice",
            last_name="Developer",
            email="alice.dev@techcorp.com",
            phone="+1-555-0102",
            designation="Software Developer",
            department_id=it_dept.id,
            manager_id=manager.id,
            hire_date=datetime.now() - timedelta(days=365)
        )
        employee2 = Employee(
            company_id=company_id,
            employee_id=f"EMP-{uuid.uuid4().hex[:8].upper()}",
            first_name="Bob",
            last_name="Tester",
            email="bob.test@techcorp.com",
            phone="+1-555-0103",
            designation="QA Tester",
            department_id=it_dept.id,
            manager_id=manager.id,
            hire_date=datetime.now() - timedelta(days=180)
        )
        db.add_all([employee1, employee2])
        db.flush()
        
        # ===== ASSET CATEGORIES =====
        computers = AssetCategory(
            name="Computers",
            code="CAT-COMP",
            description="Desktop and laptop computers"
        )
        peripherals = AssetCategory(
            name="Peripherals",
            code="CAT-PERIPH",
            description="Keyboards, mice, monitors, etc."
        )
        furniture = AssetCategory(
            name="Furniture",
            code="CAT-FURN",
            description="Desks, chairs, cabinets"
        )
        db.add_all([computers, peripherals, furniture])
        db.flush()
        
        # ===== ASSET TYPES =====
        laptop = AssetType(
            name="Laptop",
            code="TYPE-LAPTOP",
            category_id=computers.id,
            description="Portable computer"
        )
        desktop = AssetType(
            name="Desktop Computer",
            code="TYPE-DESKTOP",
            category_id=computers.id,
            description="Stationary computer"
        )
        monitor = AssetType(
            name="Monitor",
            code="TYPE-MONITOR",
            category_id=peripherals.id,
            description="Display monitor"
        )
        desk = AssetType(
            name="Desk",
            code="TYPE-DESK",
            category_id=furniture.id,
            description="Work desk"
        )
        db.add_all([laptop, desktop, monitor, desk])
        db.flush()
        
        # ===== ASSETS =====
        asset1 = Asset(
            company_id=company_id,
            asset_code="AST-001",
            name="MacBook Pro 14\" 2024",
            description="High-performance laptop for development",
            asset_type_id=laptop.id,
            category_id=computers.id,
            serial_number="SN-MB-001-2024",
            manufacturer="Apple",
            model="MacBook Pro",
            purchase_date=date.today() - timedelta(days=120),
            purchase_cost=2500.00,
            status="active",
            location_id=hq_location.id,
            notes="Primary development machine"
        )
        asset2 = Asset(
            company_id=company_id,
            asset_code="AST-002",
            name="Dell XPS 15",
            description="Developer laptop",
            asset_type_id=laptop.id,
            category_id=computers.id,
            serial_number="SN-DELL-001-2024",
            manufacturer="Dell",
            model="XPS 15",
            purchase_date=date.today() - timedelta(days=200),
            purchase_cost=1800.00,
            status="active",
            location_id=branch_location.id,
            notes="QA testing laptop"
        )
        asset3 = Asset(
            company_id=company_id,
            asset_code="AST-003",
            name="Dell UltraSharp 27\" Monitor",
            description="4K display monitor",
            asset_type_id=monitor.id,
            category_id=peripherals.id,
            serial_number="SN-DELL-MON-001",
            manufacturer="Dell",
            model="U2724D",
            purchase_date=date.today() - timedelta(days=300),
            purchase_cost=600.00,
            status="active",
            location_id=hq_location.id,
            notes="Primary monitor"
        )
        asset4 = Asset(
            company_id=company_id,
            asset_code="AST-004",
            name="Ergonomic Office Desk",
            description="Adjustable height desk",
            asset_type_id=desk.id,
            category_id=furniture.id,
            serial_number="SN-DESK-001",
            manufacturer="Herman Miller",
            model="Aeron Desk",
            purchase_date=date.today() - timedelta(days=400),
            purchase_cost=800.00,
            status="active",
            location_id=hq_location.id,
            notes="Sit-stand desk"
        )
        db.add_all([asset1, asset2, asset3, asset4])
        db.flush()
        
        # ===== ASSET ASSIGNMENTS =====
        assignment1 = AssetAssignment(
            asset_id=asset1.id,
            employee_id=employee1.id,
            assigned_date=datetime.now() - timedelta(days=100),
            status="assigned"
        )
        assignment2 = AssetAssignment(
            asset_id=asset2.id,
            employee_id=employee2.id,
            assigned_date=datetime.now() - timedelta(days=180),
            status="assigned"
        )
        assignment3 = AssetAssignment(
            asset_id=asset3.id,
            employee_id=employee1.id,
            assigned_date=datetime.now() - timedelta(days=250),
            status="assigned"
        )
        assignment4 = AssetAssignment(
            asset_id=asset4.id,
            employee_id=manager.id,
            assigned_date=datetime.now() - timedelta(days=380),
            status="assigned"
        )
        db.add_all([assignment1, assignment2, assignment3, assignment4])
        db.flush()
        
        # ===== MAINTENANCE RECORDS =====
        maintenance1 = MaintenanceRecord(
            asset_id=asset1.id,
            maintenance_type="preventive",
            description="Regular software update and disk cleanup",
            scheduled_date=datetime.now() + timedelta(days=30),
            cost=50.00,
            status="scheduled"
        )
        maintenance2 = MaintenanceRecord(
            asset_id=asset2.id,
            maintenance_type="repair",
            description="Keyboard replacement",
            scheduled_date=datetime.now() + timedelta(days=15),
            cost=150.00,
            status="scheduled"
        )
        maintenance3 = MaintenanceRecord(
            asset_id=asset3.id,
            maintenance_type="preventive",
            description="Cleaning and cable management",
            scheduled_date=datetime.now() + timedelta(days=60),
            cost=25.00,
            status="scheduled"
        )
        db.add_all([maintenance1, maintenance2, maintenance3])
        db.flush()
        
        # ===== WARRANTIES =====
        warranty1 = Warranty(
            asset_id=asset1.id,
            vendor_name="Apple Care",
            warranty_type="extended",
            start_date=date.today() - timedelta(days=120),
            expiry_date=date.today() + timedelta(days=245),
            warranty_period_months=36,
            coverage_details="Accidental damage and hardware failure coverage",
            coverage_limit=500.00
        )
        warranty2 = Warranty(
            asset_id=asset2.id,
            vendor_name="Dell ProSupport",
            warranty_type="standard",
            start_date=date.today() - timedelta(days=200),
            expiry_date=date.today() + timedelta(days=165),
            warranty_period_months=24,
            coverage_details="Hardware warranty and technical support",
            coverage_limit=300.00
        )
        db.add_all([warranty1, warranty2])
        db.flush()
        
        # ===== DEPRECIATION SCHEDULES =====
        depr1 = DepreciationSchedule(
            asset_id=asset1.id,
            year=2024,
            month=11,
            depreciation_rate=0.20,
            depreciation_amount=416.67,
            accumulated_depreciation=416.67
        )
        depr2 = DepreciationSchedule(
            asset_id=asset2.id,
            year=2024,
            month=11,
            depreciation_rate=0.25,
            depreciation_amount=375.00,
            accumulated_depreciation=750.00
        )
        db.add_all([depr1, depr2])
        
        # Commit all changes
        db.commit()
        print("✅ Database seeded with test data successfully!")
        print(f"   - 1 Company")
        print(f"   - 2 Departments")
        print(f"   - 2 Locations")
        print(f"   - 3 Employees")
        print(f"   - 3 Asset Categories")
        print(f"   - 4 Asset Types")
        print(f"   - 4 Assets")
        print(f"   - 4 Asset Assignments")
        print(f"   - 3 Maintenance Records")
        print(f"   - 2 Warranties")
        print(f"   - 2 Depreciation Schedules")
        
    except Exception as e:
        db.rollback()
        print(f"❌ Error seeding database: {e}")
        raise
    finally:
        db.close()


if __name__ == "__main__":
    seed_database()
