from django.db import models
from datetime import datetime
from django.utils import timezone
from ckeditor.fields import RichTextField

# --------------------------------------------------
# CHOICES (MUST BE OUTSIDE THE MODEL)
# --------------------------------------------------

STATE_CHOICES = (
    ('AL', 'Alabama'),
    ('AK', 'Alaska'),
    ('AZ', 'Arizona'),
    ('AR', 'Arkansas'),
    ('CA', 'California'),
    ('CO', 'Colorado'),
    ('CT', 'Connecticut'),
    ('DE', 'Delaware'),
    ('DC', 'District Of Columbia'),
    ('FL', 'Florida'),
    ('GA', 'Georgia'),
    ('HI', 'Hawaii'),
    ('ID', 'Idaho'),
    ('IL', 'Illinois'),
    ('IN', 'Indiana'),
    ('IA', 'Iowa'),
    ('KS', 'Kansas'),
    ('KY', 'Kentucky'),
    ('LA', 'Louisiana'),
    ('ME', 'Maine'),
    ('MD', 'Maryland'),
    ('MA', 'Massachusetts'),
    ('MI', 'Michigan'),
    ('MN', 'Minnesota'),
    ('MS', 'Mississippi'),
    ('MO', 'Missouri'),
    ('MT', 'Montana'),
    ('NE', 'Nebraska'),
    ('NV', 'Nevada'),
    ('NH', 'New Hampshire'),
    ('NJ', 'New Jersey'),
    ('NM', 'New Mexico'),
    ('NY', 'New York'),
    ('NC', 'North Carolina'),
    ('ND', 'North Dakota'),
    ('OH', 'Ohio'),
    ('OK', 'Oklahoma'),
    ('OR', 'Oregon'),
    ('PA', 'Pennsylvania'),
    ('RI', 'Rhode Island'),
    ('SC', 'South Carolina'),
    ('SD', 'South Dakota'),
    ('TN', 'Tennessee'),
    ('TX', 'Texas'),
    ('UT', 'Utah'),
    ('VT', 'Vermont'),
    ('VA', 'Virginia'),
    ('WA', 'Washington'),
    ('WV', 'West Virginia'),
    ('WI', 'Wisconsin'),
    ('WY', 'Wyoming'),
)

YEAR_CHOICES = [(year, year) for year in range(2000, datetime.now().year + 1)]

DOOR_CHOICES = (
    ('2', '2'),
    ('3', '3'),
    ('4', '4'),
    ('5', '5'),
    ('6', '6'),
)

FEATURE_CHOICES = [
    'Cruise Control',
    'Audio Interface',
    'Airbags',
    'Air Conditioning',
    'Seat Heating',
    'Alarm System',
    'Park Assist',
    'Power Steering',
    'Reversing Camera',
    'Direct Fuel Injection',
    'Auto Start/Stop',
    'Wind Deflector',
    'Bluetooth Handset',
]

# --------------------------------------------------
# CAR MODEL (ONLY ONE)
# --------------------------------------------------
class Car(models.Model):
    car_title = models.CharField(max_length=255)

    state = models.CharField(choices=STATE_CHOICES, max_length=100)
    city = models.CharField(max_length=100)

    color = models.CharField(max_length=100)
    model = models.CharField(max_length=100)

    year = models.IntegerField(choices=YEAR_CHOICES)
    condition = models.CharField(max_length=100)

    price = models.IntegerField()
    description = RichTextField()

    # IMAGES
    car_photo = models.ImageField(upload_to='photos/%Y/%m/%d/')
    car_photo_1 = models.ImageField(upload_to='photos/%Y/%m/%d/', blank=True, null=True)
    car_photo_2 = models.ImageField(upload_to='photos/%Y/%m/%d/', blank=True, null=True)
    car_photo_3 = models.ImageField(upload_to='photos/%Y/%m/%d/', blank=True, null=True)
    car_photo_4 = models.ImageField(upload_to='photos/%Y/%m/%d/', blank=True, null=True)

    # FEATURES (JSON instead of MultiSelectField)
    features = models.JSONField(default=list, blank=True)

    body_style = models.CharField(max_length=100)
    engine = models.CharField(max_length=100)
    transmission = models.CharField(max_length=100)
    interior = models.CharField(max_length=100)

    miles = models.IntegerField()
    doors = models.CharField(choices=DOOR_CHOICES, max_length=10)
    passengers = models.IntegerField()

    vin_no = models.CharField(max_length=100)
    milage = models.IntegerField()
    fuel_type = models.CharField(max_length=50)
    no_of_owners = models.CharField(max_length=100)

    is_featured = models.BooleanField(default=False)

    # Keep IntegerField for compatibility with your old DB
    user_id = models.IntegerField()

    created_date = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.car_title
