from django.core.management.base import BaseCommand
from listings.models import Listing


class Command(BaseCommand):
    help = "Seed the database with sample listings"

    def handle(self, *args, **kwargs):
        sample_listings = [
            {
                "title": "Beachside Villa",
                "description": "A beautiful villa near the beach.",
                "location": "Cape Town",
                "price_per_night": 2500.00,
            },
            {
                "title": "Mountain Cabin",
                "description": "Cozy cabin with mountain views.",
                "location": "Drakensberg",
                "price_per_night": 1800.00,
            },
            {
                "title": "City Apartment",
                "description": "Modern apartment in the city center.",
                "location": "Johannesburg",
                "price_per_night": 1200.00,
            },
        ]

        for listing_data in sample_listings:
            Listing.objects.create(**listing_data)

        self.stdout.write(
            self.style.SUCCESS("Database seeded successfully!")
        )
        