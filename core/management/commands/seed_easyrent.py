"""Idempotent database seed command for EasyRent initial categories, demo users, and fleet."""

from datetime import date, timedelta
from django.core.management.base import BaseCommand
from bookings.models import Booking
from users.models import User
from vehicles.models import Category, Vehicle


CATEGORIES = [
    ("Electric", "electric", "Zero-emission performance sedans and long-range EVs."),
    ("SUV", "suv", "All-wheel-drive utility and refined touring versatility."),
    ("Sports", "sports", "Lightweight driver-focused coupes and grand tourers."),
    ("Sedan", "sedan", "Balanced executive and urban four-door comfort."),
    ("Luxury", "luxury", "Flagship craftsmanship with whisper-quiet cabin refinement."),
    ("Van", "van", "Spacious multi-passenger touring vans for group travel."),
]

CLOUDINARY_IMAGES = {
    "electric": "https://res.cloudinary.com/dhxmgl25b/image/upload/v1796156308/car_electric_sedan_1796148460285_nvww8w.jpg",
    "suv": "https://res.cloudinary.com/dhxmgl25b/image/upload/v1796156308/car_luxury_suv_1796148458327_h0zpsk.jpg",
    "sports": "https://res.cloudinary.com/dhxmgl25b/image/upload/v1796156308/car_sports_coupe_1796148460714_y5epih.jpg",
    "sedan": "https://res.cloudinary.com/dhxmgl25b/image/upload/v1796156308/car_executive_sedan_1796148460468_u5zalb.jpg",
    "luxury": "https://res.cloudinary.com/dhxmgl25b/image/upload/v1796156310/hero_modern_fleet_1796148457674_lgyvlw.jpg",
    "van": "https://res.cloudinary.com/dhxmgl25b/image/upload/v1796156308/car_adventure_van_1796148464688_fzyyph.jpg",
}

LEGACY_TO_CLOUDINARY = {
    "/src/assets/images/car_electric_sedan_1796148460285.jpg": CLOUDINARY_IMAGES["electric"],
    "/src/assets/images/car_luxury_suv_1796148458327.jpg": CLOUDINARY_IMAGES["suv"],
    "/src/assets/images/car_sports_coupe_1796148460714.jpg": CLOUDINARY_IMAGES["sports"],
    "/src/assets/images/car_executive_sedan_1796148460468.jpg": CLOUDINARY_IMAGES["sedan"],
    "/src/assets/images/hero_modern_fleet_1796148457674.jpg": CLOUDINARY_IMAGES["luxury"],
    "/src/assets/images/car_adventure_van_1796148464688.jpg": CLOUDINARY_IMAGES["van"],
}


class Command(BaseCommand):
    help = "Seed EasyRent categories, demo owner/client accounts, and sample fleet (idempotent)."

    def handle(self, *args, **options):
        category_map = {}
        for name, slug, description in CATEGORIES:
            cat, _ = Category.objects.get_or_create(
                slug=slug,
                defaults={"name": name, "description": description},
            )
            category_map[slug] = cat

        owner, owner_created = User.objects.get_or_create(
            email="owner@easyrent.app",
            defaults={
                "username": "owner@easyrent.app",
                "full_name": "Elena Vance",
                "phone": "+1 (415) 555-0148",
                "role": User.ROLE_OWNER,
            },
        )
        if owner_created:
            owner.set_password("OwnerPass123!")
            owner.save()

        client, client_created = User.objects.get_or_create(
            email="client@easyrent.app",
            defaults={
                "username": "client@easyrent.app",
                "full_name": "Marcus Chen",
                "phone": "+1 (415) 555-0192",
                "role": User.ROLE_CLIENT,
            },
        )
        if client_created:
            client.set_password("ClientPass123!")
            client.save()

        if Vehicle.objects.count() == 0:
            sample_vehicles = [
                {
                    "category": category_map["electric"],
                    "title": "Tesla Model S Dual Motor",
                    "make": "Tesla",
                    "model_name": "Model S",
                    "year": 2026,
                    "daily_rate": 165,
                    "location": "San Francisco, CA",
                    "seats": 5,
                    "transmission": "Automatic",
                    "fuel_type": "Electric",
                    "description": (
                        "Pearl-white dual-motor fastback with 402-mile EPA range, panoramic glass "
                        "roof, adaptive air suspension, and Supercharger network access."
                    ),
                    "image_url": CLOUDINARY_IMAGES["electric"],
                },
                {
                    "category": category_map["suv"],
                    "title": "Audi Q8 e-tron Quattro",
                    "make": "Audi",
                    "model_name": "Q8 e-tron",
                    "year": 2026,
                    "daily_rate": 148,
                    "location": "Seattle, WA",
                    "seats": 5,
                    "transmission": "Automatic",
                    "fuel_type": "Electric",
                    "description": (
                        "Graphite-metallic all-wheel-drive luxury SUV built for Pacific Northwest "
                        "roads, complete with acoustic glass, heated leather seats, and generous luggage capacity."
                    ),
                    "image_url": CLOUDINARY_IMAGES["suv"],
                },
                {
                    "category": category_map["sports"],
                    "title": "Alpine A110 GT Coupe",
                    "make": "Alpine",
                    "model_name": "A110 GT",
                    "year": 2025,
                    "daily_rate": 210,
                    "location": "Los Angeles, CA",
                    "seats": 2,
                    "transmission": "Automatic",
                    "fuel_type": "Petrol",
                    "description": (
                        "Featherweight mid-engine grand touring coupe finished in deep cobalt blue. "
                        "Razor-sharp steering and dual-clutch paddles tailored for coastal canyon drives."
                    ),
                    "image_url": CLOUDINARY_IMAGES["sports"],
                },
                {
                    "category": category_map["sedan"],
                    "title": "BMW 540i xDrive Executive",
                    "make": "BMW",
                    "model_name": "540i xDrive",
                    "year": 2026,
                    "daily_rate": 128,
                    "location": "Chicago, IL",
                    "seats": 5,
                    "transmission": "Automatic",
                    "fuel_type": "Hybrid",
                    "description": (
                        "Obsidian-black mild-hybrid inline-six executive sedan pairing effortless "
                        "highway composure with wireless CarPlay, surround cameras, and driver assistance."
                    ),
                    "image_url": CLOUDINARY_IMAGES["sedan"],
                },
                {
                    "category": category_map["luxury"],
                    "title": "Mercedes-Benz EQS 580 4MATIC",
                    "make": "Mercedes-Benz",
                    "model_name": "EQS 580",
                    "year": 2026,
                    "daily_rate": 245,
                    "location": "Miami, FL",
                    "seats": 5,
                    "transmission": "Automatic",
                    "fuel_type": "Electric",
                    "description": (
                        "Flagship silver grand tourer featuring rear-axle steering, Burmester 3D "
                        "surround sound, multicontour lounge seating, and whisper-silent cabin isolation."
                    ),
                    "image_url": CLOUDINARY_IMAGES["luxury"],
                },
                {
                    "category": category_map["van"],
                    "title": "Mercedes-Benz V-Class Tourer",
                    "make": "Mercedes-Benz",
                    "model_name": "V-Class",
                    "year": 2025,
                    "daily_rate": 135,
                    "location": "Denver, CO",
                    "seats": 7,
                    "transmission": "Automatic",
                    "fuel_type": "Diesel",
                    "description": (
                        "Satin-silver seven-passenger luxury tourer with dual power sliding doors, "
                        "modular captain chairs, tri-zone climate control, and ample ski or luggage storage."
                    ),
                    "image_url": CLOUDINARY_IMAGES["van"],
                },
            ]

            created_vehicles = [
                Vehicle.objects.create(owner=owner, **item) for item in sample_vehicles
            ]

            if Booking.objects.count() == 0 and len(created_vehicles) >= 2:
                today = date.today()
                Booking.objects.create(
                    vehicle=created_vehicles[0],
                    client=client,
                    start_date=today + timedelta(days=8),
                    end_date=today + timedelta(days=10),
                    notes="Airport pickup at SFO Terminal 2.",
                )
                Booking.objects.create(
                    vehicle=created_vehicles[1],
                    client=client,
                    start_date=today + timedelta(days=18),
                    end_date=today + timedelta(days=20),
                    notes="Weekend trip to Snoqualmie.",
                )
        else:
            # Upgrade any previously seeded local asset paths to Cloudinary HTTPS URLs
            for legacy_path, cloud_url in LEGACY_TO_CLOUDINARY.items():
                Vehicle.objects.filter(image_url=legacy_path).update(image_url=cloud_url)

        self.stdout.write(self.style.SUCCESS("EasyRent seed completed successfully."))
