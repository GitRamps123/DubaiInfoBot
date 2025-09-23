class DubaiKnowledge:
    def __init__(self):
        self.knowledge_base = {
            "dining": {
                "info": "Dubai offers world-class dining from street food to Michelin-starred restaurants",
                "popular_areas": ["Dubai Mall", "JBR", "Dubai Marina", "DIFC", "Jumeirah", "Downtown"],
                "cuisines": {
                    "arabic": ["Al Hadheerah", "Al Fanar", "Arabian Tea House"],
                    "indian": ["Tresind", "Carnival by Tresind", "Bombay Borough"],
                    "asian": ["Nobu", "Zuma", "Hakkasan", "Buddha Bar"],
                    "european": ["La Petite Maison", "Ossiano", "Nathan Outlaw"],
                    "international": ["Atmosphere", "Burj Al Arab restaurants", "DIFC restaurants"]
                },
                "detailed_restaurants": {
                    "indian_pakistani": {
                        "al_ibrahimi_restaurant": {
                            "name": "Al Ibrahimi Restaurant",
                            "location": "Deira, near Gold Souk",
                            "address": "Al Sabkha Road, Deira, Dubai",
                            "cuisine": "Pakistani/Indian",
                            "specialties": ["Flavorful biryani", "Traditional curries", "Tandoor dishes"],
                            "price_range": "Affordable (AED 25-60 per person)",
                            "contact": "+971 4 226 1119",
                            "website": "www.alibrahimirestaurant.ae",
                            "hours": "Daily 12:00 PM - 12:00 AM",
                            "highlights": "Known for authentic flavors and generous portions"
                        },
                        "biryani_pot": {
                            "name": "Biryani Pot",
                            "location": "Multiple locations (Dubai Marina, Jumeirah)",
                            "address": "Marina Walk, Dubai Marina & Beach Road, Jumeirah",
                            "cuisine": "Indian",
                            "specialties": ["Hyderabadi biryani", "Dum biryani", "Lucknowi biryani"],
                            "price_range": "Moderate (AED 45-85 per person)",
                            "contact": "+971 4 425 7373",
                            "website": "www.biryanipot.com",
                            "hours": "Daily 12:00 PM - 1:00 AM",
                            "highlights": "Specializes in various types of authentic Indian biryani"
                        },
                        "gazebo_restaurant": {
                            "name": "Gazebo Restaurant",
                            "location": "Multiple locations (JLT, Karama, Sharjah)",
                            "address": "Cluster R, JLT & Al Karama Shopping Complex",
                            "cuisine": "Pakistani/North Indian",
                            "specialties": ["Seekh kebabs", "Karahi dishes", "Fresh naan"],
                            "price_range": "Affordable (AED 30-70 per person)",
                            "contact": "+971 4 427 4224",
                            "website": "www.gazebogroup.com",
                            "hours": "Daily 12:00 PM - 2:00 AM",
                            "highlights": "Famous for authentic Pakistani flavors and live cooking"
                        },
                        "kamat_restaurant": {
                            "name": "Kamat Restaurant",
                            "location": "Multiple locations (Karama, Bur Dubai)",
                            "address": "Al Karama Shopping Complex, Street 18A",
                            "cuisine": "South Indian",
                            "specialties": ["Dosas", "Idli", "Vegetarian thalis"],
                            "price_range": "Budget (AED 15-40 per person)",
                            "contact": "+971 4 396 4647",
                            "website": "www.kamathotels.com",
                            "hours": "Daily 6:00 AM - 11:00 PM",
                            "highlights": "Popular for authentic South Indian breakfast and vegetarian meals"
                        }
                    },
                    "arabic_emirati": {
                        "al_fanar": {
                            "name": "Al Fanar Restaurant & Cafe",
                            "location": "Multiple locations (Dubai Festival City, JBR)",
                            "address": "Dubai Festival City Mall & JBR The Walk",
                            "cuisine": "Traditional Emirati",
                            "specialties": ["Al Machboos", "Luqaimat", "Traditional Arabic coffee"],
                            "price_range": "Moderate (AED 60-120 per person)",
                            "contact": "+971 4 232 8884",
                            "website": "www.alfanarrestaurant.com",
                            "hours": "Daily 8:00 AM - 12:00 AM",
                            "highlights": "Authentic Emirati cuisine in traditional setting"
                        },
                        "al_khayma_heritage_restaurant": {
                            "name": "Al Khayma Heritage Restaurant",
                            "location": "Al Seef, Dubai Creek",
                            "address": "Al Seef Heritage District, Bur Dubai",
                            "cuisine": "Traditional Emirati & Arabic",
                            "specialties": ["Traditional majlis dining", "Emirati breakfast", "Arabic mezze"],
                            "price_range": "Moderate (AED 80-150 per person)",
                            "contact": "+971 4 359 9292",
                            "website": "www.alkhaymarestaurant.ae",
                            "hours": "Daily 7:00 AM - 11:00 PM",
                            "highlights": "Michelin Bib Gourmand, authentic heritage atmosphere"
                        }
                    },
                    "fine_dining": {
                        "tresind_studio": {
                            "name": "Trèsind Studio",
                            "location": "St. Regis Gardens, The Palm Jumeirah",
                            "address": "The St. Regis Gardens, Palm Jumeirah",
                            "cuisine": "Modern Indian",
                            "specialties": ["Progressive Indian cuisine", "Tasting menu", "60% vegetarian options"],
                            "price_range": "Ultra-luxury (AED 800+ per person)",
                            "contact": "+971 4 571 8888",
                            "website": "www.tresind.com",
                            "reservations": "reservations@tresind.com",
                            "hours": "Tuesday-Sunday 7:00 PM - 12:00 AM (Closed Mondays)",
                            "highlights": "3 Michelin stars, #11 World's 50 Best Restaurants 2024"
                        },
                        "fzn_restaurant": {
                            "name": "FZN by Björn Frantzén",
                            "location": "Atlantis The Palm",
                            "address": "Atlantis The Palm, Crescent Road, Palm Jumeirah",
                            "cuisine": "Modern European with Scandinavian influences",
                            "specialties": ["Multi-stage dining experience", "Innovative Nordic cuisine"],
                            "price_range": "Ultra-luxury (AED 2000+ tasting menu)",
                            "contact": "+971 4 426 1000",
                            "website": "www.atlantis.com/dubai/dining/fzn",
                            "reservations": "dining.reservations@atlantis.com",
                            "hours": "Tuesday-Saturday 6:30 PM - 11:00 PM (Closed Sunday-Monday)",
                            "highlights": "3 Michelin stars, intimate 27-seat restaurant"
                        }
                    },
                    "nightlife_venues": {
                        "soho_garden": {
                            "name": "Soho Garden",
                            "location": "Near the Meydan Racecourse",
                            "address": "Meydan Road, Nad Al Sheba, Dubai",
                            "vibe": "A blend of indoor and outdoor spaces with a lively atmosphere",
                            "highlights": "Offers a variety of music genres and a vibrant crowd, perfect for couples looking to dance and socialize",
                            "contact": "+971 4 317 3999",
                            "website": "www.sohogardendubai.com",
                            "hours": "Thursday-Saturday 9:00 PM - 3:00 AM",
                            "reservations": "Suggested for weekends",
                            "dress_code": "Smart casual to elegant",
                            "age_requirement": "21+"
                        },
                        "ce_la_vie": {
                            "name": "CÉ LA VIE",
                            "location": "Address Sky View Hotel",
                            "address": "54th Floor, Address Sky View, Dubai",
                            "vibe": "Chic rooftop venue with a stunning view of the Burj Khalifa",
                            "highlights": "Great for cocktails and enjoying the city skyline, sophisticated atmosphere",
                            "contact": "+971 4 873 8998",
                            "website": "www.cellavierooftop.com",
                            "hours": "Daily 5:00 PM - 2:00 AM",
                            "reservations": "Highly recommended due to its popularity",
                            "dress_code": "Smart casual, no shorts or flip-flops",
                            "age_requirement": "21+"
                        },
                        "zero_gravity": {
                            "name": "Zero Gravity",
                            "location": "Dubai Marina",
                            "address": "Dubai Marina Beach, Dubai",
                            "vibe": "Beach club and nightclub with pool and sea views",
                            "highlights": "Beach parties, pool events, international DJs, sunset views",
                            "contact": "+971 4 399 0009",
                            "website": "www.0-gravity.ae",
                            "hours": "Daily 10:00 AM - 2:00 AM",
                            "reservations": "Required for VIP areas and events",
                            "dress_code": "Beach casual during day, smart casual at night",
                            "age_requirement": "21+"
                        },
                        "white_dubai": {
                            "name": "White Dubai",
                            "location": "Meydan Racecourse",
                            "address": "Meydan Hotel, Nad Al Sheba, Dubai",
                            "vibe": "Premium rooftop nightclub with panoramic city views",
                            "highlights": "World-class DJs, exclusive parties, stunning rooftop setting",
                            "contact": "+971 4 381 4555",
                            "website": "www.whitedubai.com",
                            "hours": "Thursday-Saturday 10:00 PM - 4:00 AM",
                            "reservations": "Essential, especially for VIP tables",
                            "dress_code": "Upscale dress code strictly enforced",
                            "age_requirement": "21+"
                        },
                        "skybar": {
                            "name": "SkyBar",
                            "location": "Four Points by Sheraton Downtown Dubai",
                            "address": "Sheikh Zayed Road, Downtown Dubai",
                            "vibe": "Casual rooftop bar with Burj Khalifa views",
                            "highlights": "Affordable drinks, great views, relaxed atmosphere",
                            "contact": "+971 4 438 0000",
                            "website": "www.marriott.com",
                            "hours": "Daily 5:00 PM - 2:00 AM",
                            "reservations": "Recommended for weekends",
                            "dress_code": "Smart casual",
                            "age_requirement": "21+"
                        }
                    }
                },
                "price_ranges": {
                    "street_food": "AED 15-30 (shawarma, falafel, local snacks)",
                    "casual_dining": "AED 50-100 (mall restaurants, cafes)",
                    "mid_range": "AED 100-200 (popular restaurants)",
                    "fine_dining": "AED 300-500+ (luxury restaurants)"
                },
                "food_types": [
                    "Emirati traditional dishes (machboos, luqaimat, khanfaroosh)",
                    "Middle Eastern (hummus, tabbouleh, kebabs)",
                    "International buffets",
                    "Seafood specialties",
                    "Vegetarian and vegan options widely available"
                ],
                "dining_tips": [
                    "Reservations recommended for popular restaurants",
                    "Many restaurants offer Friday brunch",
                    "Alcohol available in licensed restaurants",
                    "Halal food is the standard",
                    "Room service available 24/7 in most hotels"
                ],
                "best_shawarma": {
                    "top_spots": [
                        {
                            "name": "Al Mallah",
                            "location": "Multiple locations (Dhiyafah Street, JLT, etc.)",
                            "specialty": "Lebanese shawarma, mixed grill",
                            "contact": "+971 4 394 4848",
                            "price": "15-25 AED per shawarma",
                            "why_famous": "Dubai's most famous shawarma spot, open until 3 AM"
                        },
                        {
                            "name": "Shawarma Palace",
                            "location": "Al Karama, multiple branches",
                            "specialty": "Chicken and lamb shawarma",
                            "contact": "+971 4 396 3888",
                            "price": "12-20 AED per shawarma",
                            "why_famous": "Authentic taste, generous portions"
                        },
                        {
                            "name": "Automatic Restaurant",
                            "location": "Al Dhiyafah Street, Satwa",
                            "specialty": "Mixed grill, shawarma platters",
                            "contact": "+971 4 398 8008",
                            "price": "18-30 AED per meal",
                            "why_famous": "Local institution since 1978"
                        },
                        {
                            "name": "Aroos Damascus",
                            "location": "Multiple locations (JLT, Jumeirah, etc.)",
                            "specialty": "Syrian-style shawarma",
                            "contact": "+971 4 4544777",
                            "price": "20-35 AED per shawarma",
                            "why_famous": "High-quality ingredients, authentic Syrian preparation"
                        },
                        {
                            "name": "Al Reef Lebanese Bakery",
                            "location": "Multiple locations across Dubai",
                            "specialty": "Fresh bread, chicken shawarma",
                            "contact": "+971 4 398 4343",
                            "price": "10-18 AED per shawarma",
                            "why_famous": "Fresh baked bread, budget-friendly"
                        }
                    ],
                    "hidden_gems": [
                        {
                            "name": "Shawarma Station",
                            "location": "Bur Dubai, near Gold Souk",
                            "specialty": "Beef and chicken shawarma",
                            "price": "8-15 AED",
                            "note": "Local favorite, very authentic"
                        },
                        {
                            "name": "Al Tazaj",
                            "location": "Multiple locations",
                            "specialty": "Grilled chicken, shawarma wraps",
                            "price": "15-25 AED",
                            "note": "Saudi chain, excellent marinated chicken"
                        }
                    ],
                    "what_to_order": {
                        "classic": "Chicken shawarma with garlic sauce and pickles",
                        "mixed": "Half chicken, half lamb for variety",
                        "sides": "Hummus, tabbouleh, fattoush salad",
                        "drinks": "Fresh lemon mint juice, jallab"
                    },
                    "price_guide": {
                        "budget": "8-15 AED (local joints)",
                        "mid_range": "15-25 AED (popular spots)",
                        "premium": "25-40 AED (restaurant quality)"
                    },
                    "timing_tips": [
                        "Best after 8 PM when meat is freshly cooked",
                        "Avoid lunch rush (12-2 PM) for quicker service",
                        "Late night (after 10 PM) often has freshest bread",
                        "Weekend evenings are busiest but worth the wait"
                    ]
                },
                "restaurant_hours": {
                    "typical_hours": {
                        "casual_dining": "10 AM - 11 PM (most mall restaurants)",
                        "fine_dining": "12 PM - 2 AM (many upscale restaurants)",
                        "cafes": "7 AM - 11 PM (coffee shops and casual cafes)",
                        "fast_food": "24/7 or until 2 AM (many chains)",
                        "hotel_restaurants": "6 AM - 2 AM (varies by hotel)"
                    },
                    "late_night_options": [
                        "McDonald's, KFC, Subway (many 24/7 locations)",
                        "Al Mallah (Lebanese, open until 3 AM)",
                        "Ravi Restaurant (Pakistani, open until 2 AM)",
                        "Hotel room service (most hotels 24/7)",
                        "Delivery apps (Talabat, Deliveroo, Zomato)"
                    ],
                    "finding_hours": {
                        "apps": "Zomato, Talabat, Google Maps for current hours",
                        "websites": "Individual restaurant websites",
                        "phone": "Call restaurant directly for confirmation",
                        "social_media": "Instagram and Facebook pages often updated"
                    }
                },
                "alcohol": {
                    "info": "Alcohol is available in licensed venues throughout Dubai",
                    "where_to_buy": [
                        "Licensed restaurants and bars",
                        "Hotels and resorts",
                        "Dubai Duty Free (airport)",
                        "Licensed liquor stores (MMI, African + Eastern)"
                    ],
                    "rules": [
                        "Must be 21+ to purchase and consume",
                        "Residents need alcohol license for home consumption",
                        "Tourists can drink in licensed venues without license",
                        "No drinking in public spaces or streets",
                        "No alcohol during Ramadan daylight hours in public"
                    ],
                    "popular_venues": [
                        "Skybar (Four Points Sheraton) - rooftop views",
                        "Zero Gravity - beach club with pool",
                        "Atmosphere (Burj Khalifa) - world's highest bar",
                        "Buddha Bar - sophisticated cocktails",
                        "White Dubai - rooftop nightclub"
                    ]
                },
                "brunch": {
                    "info": "Friday brunch is a Dubai institution and social event",
                    "when": "Fridays, typically 12 PM - 4 PM",
                    "style": "All-you-can-eat buffets with free-flowing drinks",
                    "popular_venues": [
                        "Saffron (Atlantis) - AED 399 with alcohol",
                        "Al Qasr (Madinat Jumeirah) - AED 450 with alcohol", 
                        "Brunch & Cake - trendy casual brunch",
                        "The Eloquent Elephant - British-style brunch",
                        "Reform Social & Grill - gastropub brunch"
                    ],
                    "price_ranges": {
                        "soft_drinks": "AED 150-250",
                        "with_alcohol": "AED 300-600",
                        "premium": "AED 600+"
                    },
                    "tips": [
                        "Book in advance, especially for popular venues",
                        "Dress code usually smart casual",
                        "Often includes live entertainment",
                        "Family-friendly options available",
                        "Pool and beach access often included"
                    ]
                }
            },
            "shopping": {
                "info": "Dubai is a shopping paradise with luxury malls, traditional souks, and outlets",
                "major_malls": {
                    "dubai_mall": "World's largest mall - luxury brands, aquarium, ice rink, fountains",
                    "mall_of_emirates": "Ski Dubai, luxury brands, family entertainment",
                    "ibn_battuta_mall": "Themed sections, affordable shopping, hypermarket",
                    "city_centre_meira": "Family-friendly, department stores, cinema"
                },
                "traditional_markets": {
                    "gold_souk": "Traditional gold jewelry, bargaining expected, Deira location",
                    "spice_souk": "Spices, herbs, traditional remedies, aromatic experience",
                    "textile_souk": "Fabrics, clothing, tailoring services",
                    "perfume_souk": "Traditional and modern fragrances, oud specialty"
                },
                "outlets": ["Dubai Outlet Mall", "The Outlet Village - discounted luxury brands"],
                "gold_shopping": {
                    "info": "Dubai is a global hub for gold trading with competitive prices and tax-free shopping",
                    "locations": [
                        "Gold Souk (Deira) - traditional market with 300+ shops",
                        "Dubai Mall - luxury jewelry boutiques",
                        "Mall of the Emirates - international jewelry brands",
                        "Karama Market - budget-friendly options"
                    ],
                    "types": [
                        "22K and 24K gold jewelry",
                        "Diamond jewelry and engagement rings",
                        "Traditional Arabic designs",
                        "Modern international styles",
                        "Gold coins and bars"
                    ],
                    "prices": "Based on daily gold rates + making charges (AED 20-200 per gram)",
                    "tips": [
                        "Bargaining is expected in traditional souks",
                        "Fixed prices in mall stores",
                        "Check daily gold rates before shopping",
                        "Always ask for purity certificate",
                        "Compare prices across multiple shops",
                        "Best deals often in Gold Souk",
                        "Tax-free for tourists"
                    ]
                },
                "what_to_buy": [
                    "Gold and jewelry (tax-free, competitive prices)",
                    "Electronics and gadgets",
                    "Traditional perfumes and oud",
                    "Carpets and handicrafts",
                    "Luxury fashion and accessories",
                    "Dates and Middle Eastern sweets"
                ],
                "shopping_tips": [
                    "Bargaining expected in traditional souks",
                    "Fixed prices in malls",
                    "Tax-free shopping for tourists",
                    "Dubai Shopping Festival (Jan-Feb) offers great deals",
                    "Most malls open 10 AM - 10 PM (later on weekends)"
                ],
                "souvenir_shopping": {
                    "traditional_souvenirs": {
                        "arabic_items": [
                            "Oud perfume and incense",
                            "Traditional Arabic coffee sets",
                            "Pashmina shawls and scarves",
                            "Camel leather goods",
                            "Arabic calligraphy art",
                            "Traditional lanterns and lamps"
                        ],
                        "local_specialties": [
                            "Gold jewelry (18k and 22k)",
                            "Dates and Arabic sweets",
                            "Saffron and spices",
                            "Pearl jewelry",
                            "Carpets and rugs"
                        ]
                    },
                    "best_shopping_locations": {
                        "traditional_markets": [
                            {
                                "name": "Gold Souk",
                                "location": "Deira",
                                "specialties": "Gold jewelry, precious stones",
                                "metro": "Al Ras Station (Green Line)",
                                "tips": "Bargaining expected, check gold purity"
                            },
                            {
                                "name": "Spice Souk",
                                "location": "Deira, near Gold Souk",
                                "specialties": "Saffron, dates, nuts, spices",
                                "metro": "Al Ras Station",
                                "tips": "Buy saffron here - best prices in Dubai"
                            },
                            {
                                "name": "Textile Souk",
                                "location": "Bur Dubai",
                                "specialties": "Fabrics, scarves, traditional clothing",
                                "metro": "Al Ghubaiba Station",
                                "tips": "Great for pashminas and silk items"
                            }
                        ],
                        "modern_shopping": [
                            {
                                "name": "Dubai Mall",
                                "souvenirs": "Dubai-themed gifts, luxury items",
                                "stores": "Galleries Lafayette, souvenir shops",
                                "prices": "Higher but fixed pricing"
                            },
                            {
                                "name": "Mall of the Emirates",
                                "souvenirs": "Local brands, perfumes, chocolates",
                                "features": "Ski Dubai merchandise available"
                            },
                            {
                                "name": "Global Village",
                                "season": "October to April",
                                "souvenirs": "International and local items",
                                "features": "Cultural pavilions, affordable prices"
                            }
                        ]
                    },
                    "specialty_souvenir_shops": [
                        {
                            "name": "Arabian Oud",
                            "locations": "Multiple malls",
                            "specialties": "Premium oud perfumes, oil blends",
                            "price_range": "AED 50-2000"
                        },
                        {
                            "name": "Bateel",
                            "locations": "Dubai Mall, airports",
                            "specialties": "Gourmet dates, Arabic sweets",
                            "price_range": "AED 30-200"
                        },
                        {
                            "name": "Miraj Islamic Art Centre",
                            "location": "Heritage Village",
                            "specialties": "Islamic art, calligraphy, antiques",
                            "price_range": "AED 100-5000"
                        }
                    ],
                    "price_guide": {
                        "budget_souvenirs": "AED 10-50 (keychains, magnets, small items)",
                        "mid_range": "AED 50-300 (scarves, perfumes, decorative items)",
                        "luxury_items": "AED 300-5000+ (gold jewelry, carpets, art)"
                    },
                    "souvenir_tips": {
                        "bargaining": "Expected in souks, start at 30-50% of asking price",
                        "authenticity": "Buy gold from reputable dealers, check hallmarks",
                        "customs": "Declare valuable items, keep receipts",
                        "best_times": "Evening in souks (cooler), weekdays less crowded",
                        "payment": "Cash preferred in souks, cards accepted in malls"
                    }
                }
            },
            "airport_services": {
                "luggage_storage": {
                    "info": "Dubai International Airport (DXB) offers multiple luggage storage options for travelers",
                    "locations": {
                        "terminal_1": {
                            "provider": "Smarte Carte",
                            "location": "Departures level, near check-in counters",
                            "hours": "24/7",
                            "contact": "+971 4 224 5555",
                            "sizes": {
                                "small": "AED 25 for 24 hours (up to 15kg)",
                                "medium": "AED 35 for 24 hours (up to 25kg)", 
                                "large": "AED 50 for 24 hours (up to 32kg)"
                            }
                        },
                        "terminal_3": {
                            "provider": "Left Baggage Services",
                            "location": "Departures level, Concourse A and B",
                            "hours": "24/7",
                            "contact": "+971 4 224 5555",
                            "sizes": {
                                "small": "AED 30 for 24 hours",
                                "medium": "AED 40 for 24 hours",
                                "large": "AED 60 for 24 hours"
                            }
                        }
                    },
                    "booking": {
                        "advance": "Can book online at www.dubaiairports.ae",
                        "walk_in": "Available at airport counters",
                        "payment": "Cash, card, or digital payment accepted"
                    },
                    "restrictions": [
                        "No liquids over 100ml",
                        "No prohibited items (weapons, electronics with lithium batteries)",
                        "Maximum storage period: 30 days",
                        "ID required for drop-off and collection",
                        "Insurance available for valuable items"
                    ],
                    "alternatives": {
                        "hotel_storage": "Many Dubai hotels offer luggage storage for guests",
                        "city_lockers": "Some malls have temporary storage lockers",
                        "baggage_delivery": "Airport baggage delivery services to hotels available"
                    },
                    "tips": [
                        "Book in advance during peak travel seasons",
                        "Keep storage receipt safe - required for collection",
                        "Check prohibited items list before storing",
                        "Consider hotel storage if staying in Dubai",
                        "Terminal 3 generally has more storage options"
                    ]
                },
                "electrical_info": {
                    "info": "Dubai uses different electrical standards than many countries - check requirements before travel",
                    "voltage": "230V AC, 50Hz",
                    "plug_types": {
                        "type_g": "British-style 3-pin plug (most common)",
                        "type_c": "European 2-pin plug (less common)",
                        "type_d": "Indian-style 3-pin plug (some older buildings)"
                    },
                    "uk_travelers": {
                        "adapter_needed": "No - Dubai uses same Type G plugs as UK",
                        "voltage_compatible": "Yes - both use 230V",
                        "recommendation": "UK devices work directly in Dubai without adapters"
                    },
                    "other_countries": {
                        "us_canada": {
                            "adapter_needed": "Yes - need Type G adapter",
                            "voltage": "Need voltage converter (US uses 110V, Dubai uses 230V)",
                            "devices": "Check if your device supports 100-240V input"
                        },
                        "europe": {
                            "adapter_needed": "Yes - need Type G adapter (or Type C to Type G)",
                            "voltage": "Compatible - both use 230V",
                            "devices": "Most European devices work with just plug adapter"
                        }
                    },
                    "where_to_buy": {
                        "airport": "Dubai Duty Free has adapters (AED 25-50)",
                        "malls": "Carrefour, Lulu, electronics stores (AED 15-40)",
                        "hotels": "Many hotels provide adapters on request",
                        "online_advance": "Amazon, electronics stores before travel"
                    },
                    "device_compatibility": {
                        "universal_adapters": "Work for multiple plug types, recommended for frequent travelers",
                        "phone_chargers": "Most modern chargers are dual voltage (100-240V)",
                        "laptops": "Check power brick - most support dual voltage",
                        "hair_dryers": "Often need voltage converter, check hotel amenities first"
                    },
                    "tips": [
                        "Check device labels for voltage compatibility (100-240V is universal)",
                        "Hotels often provide adapters and sometimes hair dryers",
                        "Buy adapters before travel for better prices",
                        "Universal adapters good for multiple countries",
                        "USB charging is standard worldwide"
                    ]
                }
            },
            "transportation": {
                "metro": {
                    "info": "Clean, efficient, and affordable public transport system",
                    "lines": ["Red Line (major attractions)", "Green Line (old Dubai, airport)"],
                    "hours": "Saturday-Wednesday: 5 AM - midnight, Thursday: 5 AM - 1 AM, Friday: 1 PM - 1 AM",
                    "costs": "AED 3-8.50 depending on zones",
                    "nol_card": "Required for all public transport, available at stations",
                    "women_carriages": "Pink carriages reserved for women and children"
                },
                "taxi": {
                    "types": ["RTA Taxis (cream colored)", "Uber", "Careem", "Hala Taxi app"],
                    "costs": "Starting fare AED 5, then AED 1.96/km",
                    "availability": "24/7 service available",
                    "tips": ["All taxis accept card payments", "Airport surcharge applies", "Pink taxis for women drivers available"]
                },
                "buses": {
                    "info": "Extensive RTA bus network with air conditioning",
                    "costs": "AED 2-7 depending on distance",
                    "features": "Wi-Fi available on most buses"
                },
                "driving": {
                    "license": "International driving permit accepted for tourists",
                    "parking": "Paid parking in most areas (AED 2-4/hour)",
                    "free_parking": "Fridays and public holidays",
                    "car_rental": "Available from AED 80/day, major companies present",
                    "fuel_prices": {
                        "info": "Current fuel prices in Dubai (as of October 2023)",
                        "super_98": "AED 3.31 per liter",
                        "special_95": "AED 3.20 per liter", 
                        "diesel": "AED 3.57 per liter",
                        "note": "Prices fluctuate monthly based on global oil markets",
                        "tips": [
                            "Check latest prices at petrol stations before long trips",
                            "Most rental cars use Special 95 (regular unleaded)",
                            "Budget approximately AED 50-100 for city driving per day",
                            "Major stations: ADNOC, EPPCO, ENOC widely available"
                        ]
                    }
                },
                "walking": {
                    "info": "Many areas are walkable with covered walkways",
                    "best_areas": ["Dubai Marina", "JBR", "Downtown Dubai", "DIFC"],
                    "tips": "Use covered bridges and malls during summer heat"
                }
            },
            "healthcare": {
                "hospitals": ["Dubai Hospital", "Emirates Hospital", "Mediclinic", "NMC Healthcare"],
                "emergency": "Call 999 for emergency services",
                "insurance": "Health insurance mandatory for residents"
            },
            "attractions": {
                "iconic": ["Burj Khalifa", "Burj Al Arab", "Dubai Fountain", "Palm Jumeirah"],
                "cultural": ["Dubai Museum", "Al Fahidi Historical District", "Dubai Opera"],
                "adventure": ["Desert Safari", "Dubai Aquarium", "IMG Worlds of Adventure"],
                "beaches": ["JBR Beach", "Jumeirah Beach", "La Mer", "Kite Beach"],
                "current_pricing_2025": {
                    "burj_khalifa": {
                        "price": "from AED 159",
                        "levels": "Level 124+125 standard ticket",
                        "contact": "+971 4 888 8888",
                        "hours": "Daily 8:30 AM - 11:00 PM"
                    },
                    "museum_of_future": {
                        "price": "from AED 159", 
                        "hours": "Daily 10:00 AM - 8:00 PM",
                        "features": "7 floors of future technology exhibits"
                    },
                    "desert_safari": {
                        "price": "from AED 99",
                        "inclusions": "Dune bashing, camel ride, BBQ dinner, entertainment, pickup/drop-off"
                    },
                    "aquaventure_waterpark": {
                        "price": "from AED 270",
                        "location": "Atlantis The Palm",
                        "features": "Water slides, marine exhibits, beach access"
                    },
                    "img_worlds": {
                        "price": "from AED 220",
                        "features": "Marvel, Cartoon Network, dinosaur zones"
                    },
                    "dubai_frame": {
                        "price": "from AED 48",
                        "hours": "Daily 9:00 AM - 9:00 PM"
                    },
                    "green_planet": {
                        "price": "from AED 129",
                        "features": "Indoor rainforest with 3,000 plants and animals"
                    },
                    "dubai_aquarium": {
                        "price": "from AED 199",
                        "location": "Dubai Mall",
                        "features": "Underwater tunnel, shark feeding shows"
                    },
                    "ski_dubai": {
                        "price": "from AED 240",
                        "location": "Mall of the Emirates",
                        "features": "Real snow slopes, ski lessons, penguin encounters"
                    },
                    "aya_universe": {
                        "price": "from AED 98",
                        "features": "Immersive digital art experience"
                    },
                    "la_perle": {
                        "price": "from AED 153",
                        "features": "Aqua-theatrical show with acrobatics"
                    },
                    "wild_wadi": {
                        "price": "from AED 199",
                        "location": "Jumeirah",
                        "features": "Water park with 30 rides and attractions"
                    },
                    "view_at_palm": {
                        "price": "from AED 90",
                        "location": "Palm Jumeirah",
                        "features": "360-degree observation deck"
                    },
                    "dubai_dolphinarium": {
                        "price": "from AED 50",
                        "features": "Dolphin and seal shows"
                    },
                    "xline_zipline": {
                        "price": "from AED 685",
                        "location": "Dubai Marina",
                        "features": "Urban zipline experience"
                    },
                    "deep_dive_dubai": {
                        "price": "from AED 400",
                        "features": "World's deepest diving pool"
                    },
                    "dubai_miracle_garden": {
                        "price": "from AED 115 adults, AED 90 children",
                        "area": "72,000 square metres (780,000 sq ft)",
                        "flowers": "50+ million flowers, 250 million plants",
                        "status": "World's largest flower garden",
                        "season": "Open October to April annually",
                        "hours": "Daily 9 AM - 9 PM (Mon-Fri), 9 AM - 11 PM (weekends)",
                        "location": "Dubailand district",
                        "features": [
                            "Guinness World Records holder for largest flower structure (Airbus A380)",
                            "Tallest topiary sculpture (18m Mickey Mouse weighing 35 tonnes)", 
                            "Longest flower wall (1 km with 22 million flowers)",
                            "Disney character topiary displays",
                            "Dubai Butterfly Garden (15,000 butterflies from 26 species)",
                            "Sustainable irrigation using treated wastewater (757,082 litres daily)"
                        ],
                        "best_time": "November to March for perfect weather",
                        "note": "Closed May-September due to extreme temperatures"
                    },
                    "dubai_desert_conservation_reserve": {
                        "area": "225 square kilometres (87 sq mi)",
                        "established": "2003 by Emiri decree",
                        "percentage_dubai": "5% of Dubai's total landmass",
                        "wildlife": [
                            "Largest free-roaming Arabian Oryx herd in UAE",
                            "Arabian gazelles and sand gazelles",
                            "Various birds, reptiles, and insects",
                            "Native desert flora"
                        ],
                        "location": "South-east Dubai emirate",
                        "experiences": [
                            "Al Maha Desert Resort and Spa accommodation",
                            "Wildlife conservation tours",
                            "Desert safaris with conservation focus",
                            "Stargazing experiences",
                            "Traditional Bedouin cultural activities"
                        ],
                        "conservation": "Successful Arabian Oryx reintroduction program",
                        "access": "Guided tours and luxury resort stays only",
                        "significance": "Dubai's premier nature reserve and eco-tourism destination"
                    }
                }
            },
            "events_calendar_2025": {
                "info": "Dubai hosts world-class events year-round with major festivals, concerts, and cultural celebrations",
                "featured_events": {
                    "untold_festival": {
                        "description": "International electronic music festival",
                        "type": "Music Festival",
                        "season": "March 2025",
                        "venue": "Dubai Media City Amphitheatre"
                    },
                    "dubai_comedy_festival": {
                        "description": "World-class comedians performing non-stop shows",
                        "type": "Comedy",
                        "season": "January-February 2025",
                        "venues": "Multiple theaters across Dubai"
                    },
                    "dubai_basketball": {
                        "description": "Top-tier basketball league games",
                        "type": "Sports",
                        "season": "October 2024 - May 2025",
                        "venue": "Coca-Cola Arena"
                    },
                    "shubh_live": {
                        "description": "Global Punjabi hip-hop star Middle East debut",
                        "type": "Concert",
                        "venue": "Coca-Cola Arena"
                    },
                    "sb19_live": {
                        "description": "High-energy P-pop from Southeast Asia's biggest music group",
                        "type": "Concert",
                        "venue": "Coca-Cola Arena"
                    },
                    "slavas_snow_show": {
                        "description": "Global theatrical hit performance",
                        "type": "Theater",
                        "venue": "Dubai Opera"
                    }
                },
                "seasonal_events": {
                    "dubai_shopping_festival": {
                        "period": "January - February",
                        "highlights": "Massive discounts, entertainment, fireworks, concerts"
                    },
                    "dubai_food_festival": {
                        "period": "February - March", 
                        "highlights": "Restaurant weeks, food trucks, celebrity chefs"
                    },
                    "ramadan_celebrations": {
                        "period": "March - April 2025 (varies by lunar calendar)",
                        "highlights": "Iftar experiences, cultural events, special dining"
                    },
                    "dubai_summer_surprises": {
                        "period": "June - August",
                        "highlights": "Indoor activities, mall promotions, family entertainment"
                    }
                },
                "sports_events": {
                    "dubai_tennis_championships": "February",
                    "dubai_world_cup": "March (horse racing)",
                    "dubai_marathon": "January",
                    "emirates_dubai_7s": "December (rugby)"
                }
            },
            "global_village_season_30": {
                "info": "Global Village Season 30 - milestone 30th season bringing together 90+ cultures in one magnificent destination",
                "season_dates": "October 15, 2025 to May 10, 2026",
                "highlights": {
                    "cultural_pavilions": "90+ countries represented with authentic shopping and dining",
                    "entertainment": "Over 40,000 shows and events throughout the season",
                    "dining": "200+ restaurants, cafes, and street food stalls",
                    "attractions": [
                        "EXO Planet City - futuristic attractions including Mirror Maze, 5D Cinema, Flying Theatre",
                        "Carnaval - traditional rides and games",
                        "Cyber City Danger Zone Stunt Show - fire effects, street bikes, monster trucks",
                        "Main Stage productions and cultural showcases"
                    ]
                },
                "featured_zones": {
                    "exo_planet_city": {
                        "attractions": [
                            "Mirror Maze - dazzling reflective experience",
                            "5D Cinema - multi-sensory movie experience", 
                            "Flying Theatre - breathtaking aerial journey",
                            "Galaxy Hunter - interstellar simulator"
                        ]
                    },
                    "cultural_pavilions": [
                        "Africa Pavilion",
                        "Egypt Pavilion", 
                        "Morocco Pavilion",
                        "Americas Pavilion",
                        "India Pavilion",
                        "Japan Pavilion"
                    ]
                },
                "special_experiences": {
                    "ramadan_eid": "Special Multaqa shopping experience with traditional décor",
                    "wonderers_kids_fest": "Giant board games and skill-based challenges",
                    "international_performances": "Dynamic shows by global talents"
                },
                "vip_packages": {
                    "info": "VIP Packs sold exclusively through Coca-Cola Arena website",
                    "warning": "No other vendors authorized - beware of fraud"
                },
                "practical_info": {
                    "hours": "Saturday-Wednesday: 4:00 PM - 12:00 AM, Thursday-Friday: 4:00 PM - 1:00 AM",
                    "entry_fee": "AED 25 weekdays, AED 30 weekends/holidays",
                    "location": "Exit 37, Sheikh Mohammed bin Zayed Road (E311), Dubailand",
                    "parking": "Free parking available",
                    "transport": "Shuttle buses from metro stations",
                    "special_days": "Mondays: Families and ladies only"
                },
                "ticket_pricing_2025": {
                    "general_admission": {
                        "weekdays": "AED 25 (Sunday-Wednesday)",
                        "weekends": "AED 30 (Thursday-Friday + public holidays)",
                        "online_discount": "AED 27 (vs AED 30 at gate)",
                        "free_entry": "Children under 3, seniors 65+, people of determination + 1 carer"
                    },
                    "vip_packages": {
                        "silver": "AED 1,200 - VIP entry, parking, Wonder Pass credits",
                        "gold": "AED 2,450 - Additional tickets, vouchers, discounts",
                        "platinum": "AED 3,400 - Enhanced benefits + extras",
                        "diamond": "From AED 3,500+ - Premium tier with maximum perks",
                        "mega_silver": "AED 3,350 - Includes Dubai Parks annual pass",
                        "mega_gold": "AED 4,900 - Ultimate Platinum Plus Dubai Parks pass"
                    },
                    "vip_sale_dates": {
                        "pre_booking": "September 20-26, 2025",
                        "general_sale": "September 27, 2025 at 10am",
                        "purchase_location": "Exclusively at coca-cola-arena.com",
                        "special_prize": "One VIP pack holder receives AED 30,000 prize cheque"
                    }
                }
            },
            "tourism_statistics_2025": {
                "dubai_global_ranking": {
                    "world_ranking": "3rd most visited city globally (2023 data)",
                    "us_news_rankings": {
                        "january_travel": "#15 in Best Places to Visit in January",
                        "world_destinations": "#26 in World's Best Places to Visit"
                    },
                    "annual_visitors": "17 million international visitors in 2023",
                    "2024_full_year": "18.72M international visitors (+9% vs 2023)",
                    "2025_h1_performance": "9.88M international visitors H1 2025 (+6% vs H1 2024)",
                    "2025_projection": "22M visitors projected for full year 2025 (+17.5% growth)"
                },
                "accommodation_capacity": {
                    "total_establishments": "822 hotels across Dubai (2025)",
                    "total_rooms": "152,483 hotel rooms available (2025)",
                    "hotel_breakdown": {
                        "5_star_hotels": "157 hotels with 51,809 rooms",
                        "4_star_hotels": "194 hotels with 43,283 rooms",
                        "1_3_star_hotels": "274 hotels with 28,789 rooms"
                    },
                    "2025_h1_performance": {
                        "occupancy_rate": "80.6% hotel occupancy",
                        "room_nights_sold": "22.24M (+4% YoY)",
                        "average_daily_rate": "+5% growth",
                        "revenue_per_room": "+7% increase"
                    }
                },
                "top_visitor_countries_2024": {
                    "india": "2.2M visitors (12.83%)",
                    "oman": "1.57M visitors (9.13%)",
                    "saudi_arabia": "1.45M visitors (8.47%)",
                    "united_kingdom": "1.25M visitors (7.26%)",
                    "russia": "905,520 visitors (5.28%)",
                    "united_states": "704,865 visitors (4.11%)"
                },
                "visitor_regions_2025_h1": {
                    "western_europe": "2.12M visitors (22% - largest source)",
                    "cis_eastern_europe": "15% share",
                    "south_asia": "15% share",
                    "gcc_countries": "1.51M visitors (15%)",
                    "mena_region": "1.12M visitors (11%)",
                    "northeast_southeast_asia": "9% share",
                    "americas": "7% share",
                    "africa": "4% share",
                    "australasia": "2% share"
                },
                "economic_impact": {
                    "tourism_contribution": "Significant portion of Dubai GDP",
                    "average_spend": "$553 per visitor per day (2018 data)",
                    "total_spend": "$30.82 billion tourist spending (2018)",
                    "strategy_2031": "Target 40M hotel guests and AED 450bn GDP contribution"
                }
            },
            "worlds_coolest_winter_2025": {
                "info": "UAE's national winter tourism campaign highlighting outdoor activities and experiences",
                "campaign_message": "Enjoy every moment of the #WorldsCoolestWinter in the UAE",
                "seasonal_focus": "October 2025 - April 2026 (peak winter season)",
                "activity_categories": {
                    "bazaar_markets": "Traditional shopping experiences",
                    "beaches": "Perfect weather for beach activities", 
                    "cycling_routes": "Ideal temperatures for outdoor cycling",
                    "best_islands": "Island hopping and water activities",
                    "camping_places": "Desert and mountain camping spots",
                    "caravan_camping": "RV and caravan-friendly locations",
                    "extreme_activities": "Adventure sports and adrenaline experiences",
                    "heritage_places": "Cultural and historical site visits",
                    "hidden_gems": "Off-the-beaten-path discoveries",
                    "hiking_trails": "Mountain and desert hiking opportunities",
                    "kids_activities": "Family-friendly outdoor experiences",
                    "museums": "Cultural learning in perfect weather",
                    "theme_parks": "Outdoor entertainment venues",
                    "attractions": "Sightseeing in comfortable temperatures",
                    "glamping": "Luxury camping experiences"
                },
                "dubai_specific_activities": {
                    "outdoor_attractions": "Dubai Miracle Garden, Global Village, La Mer Beach",
                    "desert_experiences": "Enhanced desert safaris, camping, stargazing",
                    "beach_activities": "Water sports, beach clubs, sunset experiences",
                    "cycling": "Al Qudra Cycle Track, Dubai Marina cycling paths",
                    "hiking": "Hatta Mountains, Jebel Jais day trips"
                },
                "weather_advantages": {
                    "temperature": "20-30°C (68-86°F) perfect for outdoor activities",
                    "humidity": "Lower humidity levels than summer",
                    "sunshine": "Clear skies and abundant sunshine",
                    "rainfall": "Minimal rainfall, ideal for planning"
                }
            },
            "hatta_day_trips": {
                "info": "Hatta is a mountainous exclave of Dubai, perfect for day trips featuring outdoor activities and cultural heritage",
                "distance_from_dubai": "134 km (83 miles), approximately 1.5-2 hours drive",
                "main_attractions": {
                    "hatta_dam": {
                        "activities": {
                            "kayaking": {
                                "info": "Paddle on the serene turquoise waters surrounded by Hajar Mountains",
                                "cost": "AED 60-80 per kayak for 1 hour",
                                "timings": "7:00 AM - 6:00 PM (seasonal variations)",
                                "contact": "+971 4 206 8888 (Hatta Wadi Hub)",
                                "tips": "Book in advance, especially weekends. Wear sunscreen and swimwear"
                            },
                            "pedal_boats": {
                                "cost": "AED 50-70 per hour",
                                "capacity": "2-4 people per boat",
                                "features": "Family-friendly, no experience required"
                            }
                        },
                        "facilities": "Changing rooms, lockers, café, parking",
                        "best_time": "Early morning or late afternoon for cooler weather"
                    },
                    "hatta_heritage_village": {
                        "info": "Restored 16th-century village showcasing traditional Emirati life",
                        "timings": "8:00 AM - 8:00 PM daily",
                        "entry_fee": "Free",
                        "highlights": [
                            "Traditional stone houses and fort",
                            "Ancient mosque and watchtowers",
                            "Falaj irrigation system",
                            "Archaeological artifacts",
                            "Traditional handicrafts displays"
                        ],
                        "guided_tours": "Available on request, no additional cost"
                    },
                    "hatta_wadi_hub": {
                        "info": "Adventure activities center and main visitor facility",
                        "contact": "+971 4 206 8888",
                        "activities": [
                            "Mountain biking (AED 50-100 for bike rental)",
                            "Hiking trails (free, various difficulty levels)",
                            "Zipline and rope courses (AED 150-250)",
                            "Axe throwing and archery (AED 50-80)"
                        ],
                        "facilities": "Restaurant, gift shop, equipment rental, parking"
                    }
                },
                "dining_options": {
                    "hatta_fort_hotel": {
                        "contact": "+971 4 852 3211",
                        "cuisine": "International and Emirati",
                        "price_range": "AED 100-200 per person",
                        "features": "Mountain views, swimming pool access"
                    },
                    "wadi_hub_restaurant": {
                        "cuisine": "Casual dining, sandwiches, local dishes",
                        "price_range": "AED 30-80 per person",
                        "features": "Outdoor seating, family-friendly"
                    },
                    "local_cafes": {
                        "options": "Traditional Arabic coffee, light snacks",
                        "price_range": "AED 15-40",
                        "note": "Several small cafés near heritage village"
                    }
                },
                "transportation": {
                    "by_car": {
                        "route": "Sheikh Mohammed Bin Zayed Road (E311) to Hatta Road (E44)",
                        "driving_time": "1.5-2 hours from Dubai center",
                        "fuel_cost": "Approximately AED 60-80 round trip",
                        "parking": "Free parking available at all attractions"
                    },
                    "by_bus": {
                        "route": "RTA Bus Route H1 from Al Ghubaiba Bus Station",
                        "cost": "AED 15-20 one way",
                        "duration": "2.5-3 hours",
                        "note": "Less convenient for day trips, limited schedule"
                    },
                    "tour_packages": {
                        "providers": "Various Dubai tour operators",
                        "cost": "AED 200-400 per person including transport",
                        "features": "Guided tours, lunch included, hotel pickup"
                    }
                },
                "sample_itinerary": {
                    "morning": [
                        "7:00 AM - Depart Dubai",
                        "8:30 AM - Arrive Hatta, breakfast at Wadi Hub",
                        "9:00 AM - Kayaking at Hatta Dam (1-2 hours)"
                    ],
                    "afternoon": [
                        "12:00 PM - Lunch at Hatta Fort Hotel",
                        "1:30 PM - Visit Hatta Heritage Village",
                        "3:00 PM - Mountain biking or hiking"
                    ],
                    "evening": [
                        "5:00 PM - Refresh and snacks",
                        "6:00 PM - Depart for Dubai",
                        "7:30-8:00 PM - Arrive Dubai"
                    ]
                },
                "what_to_bring": [
                    "Sunscreen and hat (strong mountain sun)",
                    "Comfortable hiking shoes",
                    "Swimwear for water activities",
                    "Water bottle (stay hydrated)",
                    "Camera for scenic photos",
                    "Light jacket (evenings can be cool)"
                ],
                "best_time_to_visit": {
                    "peak_season": "October to April (cooler weather, perfect for outdoor activities)",
                    "summer": "May to September - very hot, early morning visits recommended",
                    "weekday_benefits": "Less crowded, better for photography and peaceful experience"
                },
                "safety_tips": [
                    "Mountain roads can be winding - drive carefully",
                    "Check weather conditions before departure",
                    "Inform someone of your travel plans",
                    "Keep emergency contacts handy",
                    "Stay hydrated during outdoor activities"
                ]
            },
            "celebrations_and_events": {
                "new_year_celebration": {
                    "info": "Dubai hosts spectacular New Year celebrations with world-famous fireworks and events",
                    "major_events": {
                        "burj_khalifa_fireworks": {
                            "location": "Downtown Dubai, Burj Khalifa",
                            "info": "World's largest fireworks display on the world's tallest building",
                            "viewing_areas": {
                                "paid_venues": [
                                    {
                                        "name": "Burj Park",
                                        "price": "AED 500-1500 per person",
                                        "features": "Prime viewing, food and drinks included",
                                        "booking": "Tickets sell out months in advance"
                                    },
                                    {
                                        "name": "Address Downtown",
                                        "price": "AED 2000-5000 per person",
                                        "features": "Hotel packages, dinner, premium viewing",
                                        "contact": "+971 4 436 8888"
                                    }
                                ],
                                "free_viewing": [
                                    "Dubai Mall outside areas (arrive early, very crowded)",
                                    "Business Bay bridges (good distant view)",
                                    "Al Seef waterfront (partial view)"
                                ]
                            },
                            "timing": "Fireworks at exactly midnight, show lasts 6-8 minutes",
                            "crowd_tips": "Arrive 3-4 hours early, expect heavy crowds and traffic"
                        },
                        "atlantis_fireworks": {
                            "location": "Atlantis The Palm, Palm Jumeirah",
                            "info": "Spectacular fireworks over the iconic Atlantis resort",
                            "viewing_options": {
                                "atlantis_hotel": {
                                    "packages": "AED 1500-4000 per person",
                                    "features": "Gala dinner, open bar, premium viewing",
                                    "contact": "+971 4 426 2000"
                                },
                                "public_beaches": [
                                    "JBR Beach (free, arrive early)",
                                    "Kite Beach (distant view)",
                                    "La Mer (partial view)"
                                ]
                            }
                        },
                        "global_village": {
                            "celebration": "New Year Festival with cultural shows",
                            "price": "AED 25 entry",
                            "features": "International food, shopping, fireworks",
                            "family_friendly": "Yes, suitable for all ages"
                        }
                    },
                    "party_venues": {
                        "luxury_hotels": [
                            {
                                "name": "Burj Al Arab",
                                "contact": "+971 4 301 7777",
                                "price": "AED 3000-8000 per person",
                                "features": "Ultra-luxury gala dinner, champagne, live entertainment"
                            },
                            {
                                "name": "Armani Hotel Dubai",
                                "contact": "+971 4 888 3888",
                                "price": "AED 2500-6000 per person",
                                "features": "Sophisticated celebration, premium location"
                            }
                        ],
                        "nightlife_venues": [
                            {
                                "name": "WHITE Dubai",
                                "contact": "+971 4 437 0777",
                                "price": "AED 1000-3000 per person",
                                "features": "Rooftop party, international DJs"
                            },
                            {
                                "name": "Zero Gravity",
                                "contact": "+971 4 399 0009",
                                "price": "AED 800-2000 per person",
                                "features": "Beach club party, outdoor celebration"
                            }
                        ]
                    },
                    "booking_tips": {
                        "advance_booking": "Book 2-6 months in advance - popular venues sell out",
                        "package_deals": "Look for hotel + celebration packages for better value",
                        "group_bookings": "Discounts available for groups of 8+ people",
                        "cancellation_policy": "Most venues have strict no-refund policies"
                    },
                    "transportation": {
                        "metro_service": "Extended hours on New Year's Eve",
                        "traffic_warnings": "Expect severe traffic congestion around venues",
                        "parking": "Very limited, use public transport or taxi",
                        "ride_sharing": "Surge pricing applies, book in advance"
                    }
                },
                "other_celebrations": {
                    "uae_national_day": {
                        "date": "December 2nd",
                        "events": "Parades, fireworks, cultural shows",
                        "venues": "Sheikh Zayed Road, Dubai Marina, various malls",
                        "entry": "Most events are free"
                    },
                    "eid_celebrations": {
                        "events": "Traditional celebrations, shopping festivals",
                        "venues": "Malls, cultural centers, mosques",
                        "features": "Special Eid prayers, family activities, sales"
                    },
                    "christmas": {
                        "venues": "Hotels and malls with Christmas decorations",
                        "events": "Christmas markets, special dinners",
                        "note": "Dubai welcomes all religious celebrations"
                    }
                },
                "planning_tips": {
                    "weather": "December/January is perfect weather (20-25°C)",
                    "dress_code": "Smart casual to formal depending on venue",
                    "budget_planning": "New Year events are premium-priced",
                    "alternative_options": "Consider celebrating at malls or free venues",
                    "safety": "Large crowds, keep valuables secure, stay hydrated"
                },
                "ramadan_guidelines": {
                    "info": "Ramadan is the holy month of fasting for Muslims. Dubai respects this tradition while remaining welcoming to all visitors",
                    "duration": "30 days, dates vary each year (moves 10-11 days earlier annually)",
                    "key_rules_for_visitors": {
                        "public_eating_drinking": {
                            "rule": "No eating, drinking, or smoking in public during daylight hours",
                            "applies_to": "Everyone, regardless of religion or nationality",
                            "exceptions": "Private spaces, designated areas, hotel rooms",
                            "penalty": "Fines up to AED 2000 or imprisonment possible"
                        },
                        "dress_code": {
                            "rule": "Modest dress more strictly enforced during Ramadan",
                            "guidelines": "Cover shoulders, avoid short skirts/shorts, no revealing clothing",
                            "applies_where": "All public areas, shopping malls, streets",
                            "note": "Beach resorts and private pools generally more relaxed"
                        },
                        "music_and_entertainment": {
                            "rule": "Loud music and public entertainment may be restricted",
                            "affects": "Some restaurants, public events, outdoor music",
                            "exceptions": "Hotels, private venues, tourist areas often continue normally"
                        },
                        "alcohol_service": {
                            "rule": "Alcohol service may have restricted hours",
                            "typical_hours": "Usually available after sunset (Iftar time)",
                            "where": "Licensed restaurants, bars, hotels",
                            "note": "Some venues may stop service entirely during Ramadan"
                        }
                    },
                    "business_hours": {
                        "government_offices": "Reduced hours, typically 9 AM - 2 PM",
                        "banks": "Reduced hours, usually 8 AM - 1:30 PM",
                        "shopping_malls": "Often open later, extended evening hours after Iftar",
                        "restaurants": "Many close during day, reopen for Iftar (sunset)",
                        "private_companies": "Many adopt shorter working hours"
                    },
                    "iftar_and_suhoor": {
                        "iftar": {
                            "time": "Sunset (breaking the fast)",
                            "experience": "Special Iftar buffets at hotels and restaurants",
                            "prices": "AED 150-500 per person for hotel Iftar buffets",
                            "booking": "Advance reservations recommended",
                            "atmosphere": "Festive, family-oriented, traditional foods"
                        },
                        "suhoor": {
                            "time": "Pre-dawn meal before fasting begins",
                            "restaurants": "Some offer late-night/early morning Suhoor menus",
                            "timing": "Usually 2 AM - 4 AM"
                        }
                    },
                    "cultural_respect_tips": {
                        "greetings": "'Ramadan Mubarak' or 'Ramadan Kareem' are appropriate greetings",
                        "behavior": "Be extra respectful, avoid loud behavior during fasting hours",
                        "understanding": "Muslims abstain from food, drink, smoking from dawn to sunset",
                        "patience": "Services may be slower, people may be tired from fasting",
                        "charity": "Ramadan emphasizes charity - many donation opportunities available"
                    },
                    "where_to_eat_during_day": {
                        "hotels": "Most international hotels serve food normally in restaurants",
                        "private_areas": "Hotel rooms, private offices, designated eating areas",
                        "some_malls": "Limited food courts may have screened areas",
                        "airports": "Airport restaurants usually operate normally",
                        "tourist_areas": "Some areas like Dubai Marina may be more relaxed"
                    },
                    "tourist_guidance": {
                        "preparation": "Stock up on water and snacks for hotel room consumption",
                        "timing": "Plan activities around Iftar time (sunset) when city comes alive",
                        "experiences": "Try Iftar buffets for authentic cultural experience",
                        "respect": "Show cultural sensitivity - it's a holy month for many residents",
                        "opportunities": "Great time to experience Emirati culture and traditions"
                    }
                }
            },
            "desert_camping": {
                "info": "Desert camping offers an authentic Bedouin experience under the stars in Dubai's desert",
                "camping_types": {
                    "luxury_camping": {
                        "providers": [
                            {
                                "name": "Al Maha Desert Resort",
                                "contact": "+971 4 832 9900",
                                "price": "AED 3000-6000 per night",
                                "features": "Luxury tents, private pools, spa, wildlife viewing",
                                "location": "Dubai Desert Conservation Reserve"
                            },
                            {
                                "name": "Bab Al Shams Desert Resort",
                                "contact": "+971 4 832 6699",
                                "price": "AED 1500-3000 per night",
                                "features": "Traditional architecture, pool, desert activities",
                                "location": "Al Qudra Desert"
                            }
                        ]
                    },
                    "traditional_camping": {
                        "providers": [
                            {
                                "name": "Platinum Heritage",
                                "contact": "+971 4 388 4044",
                                "price": "AED 800-1200 per person",
                                "features": "Authentic Bedouin camp, camel rides, falcon shows",
                                "duration": "Overnight with dinner and breakfast"
                            },
                            {
                                "name": "Arabian Adventures",
                                "contact": "+971 4 303 4888",
                                "price": "AED 600-900 per person",
                                "features": "Traditional tents, BBQ dinner, cultural shows",
                                "activities": "Sandboarding, camel riding, henna"
                            }
                        ]
                    },
                    "budget_camping": {
                        "options": [
                            {
                                "name": "Desert Safari Companies",
                                "price": "AED 300-500 per person",
                                "features": "Basic camping, shared facilities, group experience",
                                "note": "Book through various tour operators"
                            }
                        ]
                    }
                },
                "activities_included": [
                    "Camel riding and camel farm visits",
                    "Sandboarding on desert dunes",
                    "Falcon shows and falconry demonstrations",
                    "Traditional Arabic coffee and dates",
                    "Henna painting and cultural activities",
                    "Stargazing and astronomy sessions",
                    "Traditional Emirati breakfast"
                ],
                "best_season": "October to April (cooler nights, comfortable for sleeping outdoors)",
                "what_to_bring": [
                    "Warm clothing for desert nights (can get cold)",
                    "Sunscreen and sunglasses",
                    "Camera for sunset and sunrise",
                    "Personal toiletries",
                    "Comfortable walking shoes"
                ],
                "booking_tips": {
                    "advance_booking": "2-4 weeks recommended, especially winter months",
                    "group_discounts": "Available for families and larger groups",
                    "cancellation": "Weather-dependent, most operators offer rescheduling"
                }
            },
            "falconry_experiences": {
                "info": "Falconry is the UAE's national sport and cultural heritage, deeply rooted in Bedouin tradition",
                "where_to_experience": {
                    "heritage_village": {
                        "location": "Al Fahidi Historical District",
                        "shows": "Daily falcon demonstrations",
                        "cost": "Free with heritage village entry",
                        "timings": "Multiple shows throughout the day"
                    },
                    "desert_camps": {
                        "providers": [
                            {
                                "name": "Platinum Heritage",
                                "contact": "+971 4 388 4044",
                                "experience": "Authentic falconry with Emirati falconers",
                                "price": "Included in desert safari packages",
                                "features": "Interactive experience, hold falcons, learn techniques"
                            },
                            {
                                "name": "Al Maha Desert Resort",
                                "contact": "+971 4 832 9900",
                                "experience": "Private falconry sessions for guests",
                                "price": "Included for resort guests",
                                "features": "Professional falconers, photography opportunities"
                            }
                        ]
                    },
                    "dubai_aquarium": {
                        "location": "Dubai Mall",
                        "shows": "Regular bird of prey demonstrations",
                        "contact": "+971 4 448 5200",
                        "features": "Educational shows about UAE birds"
                    }
                },
                "cultural_significance": {
                    "history": "Falconry dates back over 4000 years in the Arabian Peninsula",
                    "tradition": "Essential skill for Bedouin survival in desert hunting",
                    "modern_role": "National sport and cultural preservation",
                    "unesco_status": "UNESCO Intangible Cultural Heritage"
                },
                "falcon_types": [
                    "Peregrine Falcon (fastest bird, up to 300 km/h)",
                    "Saker Falcon (most prized in UAE falconry)",
                    "Gyr Falcon (largest and most powerful)",
                    "Barbary Falcon (traditional hunting bird)"
                ],
                "falcon_hospital": {
                    "name": "Dubai Falcon Hospital",
                    "location": "Nad Al Sheba",
                    "contact": "+971 4 337 6888",
                    "tours": "Educational tours available by appointment",
                    "services": "Medical care, breeding, training facilities"
                },
                "learning_opportunities": {
                    "beginner_sessions": "Most desert camps offer introductory experiences",
                    "advanced_training": "Private lessons available through specialized centers",
                    "equipment": "Gloves and gear provided during demonstrations",
                    "photography": "Most venues allow photos with falcons"
                }
            },
            "museums": {
                "dubai_museum": {
                    "name": "Dubai Museum",
                    "location": "Al Fahidi Fort, Bur Dubai",
                    "info": "Dubai's main museum showcasing the city's history and heritage",
                    "contact": "+971 4 353 1862",
                    "hours": "Saturday-Thursday: 8:30 AM - 8:30 PM, Friday: 2:30 PM - 8:30 PM",
                    "entry_fee": "AED 3 for adults, AED 1 for children",
                    "highlights": [
                        "Traditional Emirati life displays",
                        "Pearl diving and trading history",
                        "Archaeological artifacts from 3000 BC",
                        "Traditional dhow and house models"
                    ],
                    "metro_access": "Al Ghubaiba Station (Green Line) + 5-minute walk"
                },
                "museum_of_future": {
                    "name": "Museum of the Future",
                    "location": "Sheikh Zayed Road, near Emirates Towers",
                    "info": "Iconic torus-shaped building showcasing future innovations",
                    "contact": "+971 800 FUTURE",
                    "website": "www.museumofthefuture.ae",
                    "hours": "Daily: 10 AM - 6 PM",
                    "entry_fee": "AED 145 for adults, AED 95 for children (3-15 years)",
                    "highlights": [
                        "Space exploration simulations",
                        "Climate change solutions",
                        "Artificial intelligence exhibits",
                        "Futuristic transportation concepts"
                    ],
                    "metro_access": "Emirates Towers Station (Red Line) + 3-minute walk"
                },
                "al_shindagha_museum": {
                    "name": "Al Shindagha Museum",
                    "location": "Al Shindagha Historical District",
                    "info": "Cultural district with multiple museums about Dubai's heritage",
                    "contact": "+971 4 515 5999",
                    "website": "www.alshindaghamuseum.ae",
                    "hours": "Daily: 10 AM - 10 PM",
                    "entry_fee": "AED 15 per museum, or AED 30 for combined ticket",
                    "museums_included": [
                        "House of Sheikh Saeed Al Maktoum",
                        "Dubai Creek: Birth of a City",
                        "Perfume House",
                        "Traditional Architecture Museum"
                    ],
                    "highlights": [
                        "Historical photographs of Dubai",
                        "Traditional perfume-making",
                        "Maritime and trading history",
                        "Architectural evolution of Dubai"
                    ],
                    "metro_access": "Al Ghubaiba Station + abra across creek"
                },
                "saruq_al_hadid": {
                    "name": "Saruq Al Hadid Archaeological Museum",
                    "location": "Al Shindagha Historical District",
                    "info": "Archaeological discoveries from UAE's ancient past",
                    "contact": "+971 4 515 5999",
                    "hours": "Daily: 10 AM - 10 PM",
                    "entry_fee": "AED 15 for adults",
                    "highlights": [
                        "Bronze Age artifacts",
                        "Ancient weapons and tools",
                        "Jewelry from 3000 years ago",
                        "Interactive archaeological displays"
                    ]
                },
                "coffee_museum": {
                    "name": "Coffee Museum",
                    "location": "Al Fahidi Historical District",
                    "info": "Unique museum dedicated to coffee culture and history",
                    "contact": "+971 4 353 8777",
                    "hours": "Saturday-Thursday: 9 AM - 5 PM, Friday: 2 PM - 5 PM",
                    "entry_fee": "Free admission",
                    "highlights": [
                        "Coffee artifacts from around the world",
                        "Traditional roasting equipment",
                        "Coffee tasting sessions",
                        "History of coffee trading in the region"
                    ],
                    "metro_access": "Al Ghubaiba Station + 10-minute walk"
                },
                "coin_museum": {
                    "name": "Coin Museum",
                    "location": "Al Fahidi Historical District", 
                    "info": "Collection of rare coins and currency from the region",
                    "hours": "Saturday-Thursday: 8 AM - 7:30 PM, Friday: 3 PM - 7:30 PM",
                    "entry_fee": "AED 5 for adults, AED 2 for children",
                    "highlights": [
                        "Ancient Islamic coins",
                        "Pre-oil economy currencies",
                        "Rare Gulf region money",
                        "Evolution of UAE currency"
                    ]
                },
                "visiting_tips": {
                    "best_time": "Morning hours (10 AM - 12 PM) for cooler weather and fewer crowds",
                    "combined_visit": "Visit Dubai Museum and Al Fahidi together - walking distance",
                    "photography": "Most museums allow photography, but check specific rules",
                    "guided_tours": "Available at major museums - book in advance",
                    "transport": "Use metro + walking for most museums, taxi for comfort"
                },
                "cultural_passes": {
                    "dubai_culture_pass": "Access to multiple museums at discounted rates",
                    "tourist_packages": "Many tour operators offer combined museum visits",
                    "school_groups": "Special rates available for educational visits"
                }
            },
            "adventure_rentals": {
                "atv_quad_bikes": {
                    "info": "ATV and quad bike rentals are popular for desert adventures in Dubai",
                    "top_providers": [
                        {
                            "name": "Platinum Heritage",
                            "contact": "+971 4 388 4044",
                            "website": "www.platinum-heritage.com",
                            "location": "Desert Conservation Reserve",
                            "prices": "AED 450-650 per person (including safari)",
                            "features": "Luxury desert experience, wildlife drive, cultural activities"
                        },
                        {
                            "name": "Arabian Adventures",
                            "contact": "+971 4 303 4888",
                            "website": "www.arabian-adventures.com",
                            "location": "Multiple desert locations",
                            "prices": "AED 350-550 per person",
                            "features": "Professional guides, safety equipment, refreshments"
                        },
                        {
                            "name": "Desert Safari Dubai",
                            "contact": "+971 50 123 4567",
                            "website": "www.desertsafaridubai.com",
                            "location": "Lahbab Desert",
                            "prices": "AED 250-400 per person",
                            "features": "Budget-friendly, group bookings, pickup/drop-off"
                        },
                        {
                            "name": "Al Maha Desert Resort",
                            "contact": "+971 4 832 9900",
                            "website": "www.marriott.com/almaha",
                            "location": "Dubai Desert Conservation Reserve",
                            "prices": "AED 800-1200 per person (premium experience)",
                            "features": "Luxury resort experience, private guides, gourmet meals"
                        }
                    ],
                    "standalone_rentals": [
                        {
                            "name": "Big Red Adventure Tours",
                            "contact": "+971 55 944 4448",
                            "location": "Big Red Dune, Al Hajar",
                            "prices": "AED 180-250 per hour",
                            "features": "Self-drive options, hourly rentals, dune bashing"
                        },
                        {
                            "name": "Dune Buggy Dubai",
                            "contact": "+971 56 789 1234",
                            "location": "Margham Desert",
                            "prices": "AED 200-350 per hour",
                            "features": "Dune buggies and ATVs, guided tours, safety briefing"
                        }
                    ]
                },
                "other_adventure_rentals": {
                    "jet_skis": {
                        "locations": ["JBR Beach", "Dubai Marina", "Palm Jumeirah"],
                        "price_range": "AED 200-400 per hour",
                        "providers": "Multiple beach clubs and water sports centers"
                    },
                    "kayaks": {
                        "locations": ["Dubai Creek", "Hatta Dam", "Mangrove National Park"],
                        "price_range": "AED 100-200 per day",
                        "note": "Peaceful alternative to motorized water sports"
                    },
                    "bicycles": {
                        "locations": ["Al Qudra Cycle Track", "Downtown Dubai", "JBR"],
                        "price_range": "AED 50-150 per day",
                        "providers": "Bike rental shops and hotels"
                    }
                },
                "safety_requirements": {
                    "age_limits": "Most ATV rentals require minimum age 16-18",
                    "licenses": "Valid driving license required for most rentals",
                    "safety_gear": "Helmets and protective equipment provided",
                    "insurance": "Travel insurance recommended for adventure activities",
                    "medical_conditions": "Inform providers of any health issues"
                },
                "booking_tips": {
                    "advance_booking": "Book 24-48 hours in advance, especially weekends",
                    "group_discounts": "Better rates for groups of 4+ people",
                    "weather_dependency": "Activities may be cancelled in extreme weather",
                    "pickup_service": "Most providers offer hotel pickup/drop-off",
                    "best_time": "Early morning or late afternoon for comfort"
                },
                "desert_locations": {
                    "lahbab_desert": "Popular for red dunes, 45 minutes from Dubai",
                    "margham_desert": "Closer to city, 30 minutes drive",
                    "al_marmoom": "Conservation area, wildlife viewing possible",
                    "big_red_dune": "Famous single large dune, great for beginners"
                }
            },
            "luxury_car_rentals": {
                "lamborghini_rentals": {
                    "info": "Dubai is famous for luxury car rentals including Lamborghini and other supercars",
                    "top_providers": [
                        {
                            "name": "Luxury Car Rental Dubai",
                            "contact": "+971 50 234 5678",
                            "website": "www.luxurycarrentaldubai.com",
                            "lamborghini_models": ["Huracan", "Aventador", "Urus"],
                            "daily_rates": "AED 2,500-4,500 per day",
                            "features": "Delivery service, insurance included, 24/7 support"
                        },
                        {
                            "name": "Be VIP Luxury Car Rental",
                            "contact": "+971 4 333 1616",
                            "website": "www.bevipuae.com",
                            "lamborghini_models": ["Huracan Spyder", "Aventador SVJ"],
                            "daily_rates": "AED 3,000-5,000 per day",
                            "features": "Premium service, airport delivery, concierge support"
                        },
                        {
                            "name": "Diamond Exotic Rentals",
                            "contact": "+971 56 789 4567",
                            "website": "www.diamondexoticrentals.com",
                            "lamborghini_models": ["Huracan EVO", "Aventador S"],
                            "daily_rates": "AED 2,800-4,800 per day",
                            "features": "Flexible terms, driver service available, GPS included"
                        },
                        {
                            "name": "Elite Exotic Car Rental",
                            "contact": "+971 4 551 8888",
                            "website": "www.eliteexoticdubai.com",
                            "lamborghini_models": ["Urus SUV", "Huracan Performante"],
                            "daily_rates": "AED 2,200-4,200 per day",
                            "features": "Competitive pricing, weekly discounts, maintenance included"
                        }
                    ],
                    "other_luxury_brands": {
                        "ferrari": {
                            "models": ["F8 Tributo", "Portofino", "812 Superfast"],
                            "daily_rates": "AED 2,800-5,500 per day"
                        },
                        "porsche": {
                            "models": ["911 Turbo S", "Panamera", "Cayenne Turbo"],
                            "daily_rates": "AED 1,500-3,500 per day"
                        },
                        "bentley": {
                            "models": ["Continental GT", "Bentayga", "Flying Spur"],
                            "daily_rates": "AED 2,000-4,000 per day"
                        },
                        "rolls_royce": {
                            "models": ["Ghost", "Wraith", "Cullinan"],
                            "daily_rates": "AED 3,500-6,000 per day"
                        }
                    }
                },
                "rental_requirements": {
                    "age_minimum": "25 years old (some companies allow 21+ with higher deposit)",
                    "license": "Valid UAE/International driving license required",
                    "passport": "Original passport and UAE visa copy needed",
                    "credit_card": "Major credit card for security deposit (AED 5,000-15,000)",
                    "insurance": "Comprehensive insurance included, excess varies"
                },
                "booking_process": {
                    "advance_booking": "Book 24-48 hours in advance for best availability",
                    "delivery_options": "Most companies deliver to hotel/airport (AED 100-300 fee)",
                    "documentation": "Upload documents in advance for faster pickup",
                    "inspection": "Thorough vehicle inspection before and after rental",
                    "fuel_policy": "Usually full-to-full fuel policy"
                },
                "pricing_factors": {
                    "peak_seasons": "Higher rates during Dubai Shopping Festival, New Year, National Day",
                    "weekly_discounts": "20-30% discount for weekly rentals",
                    "monthly_rates": "Significant savings for monthly commitments",
                    "additional_costs": "Salik tolls, parking fees, traffic fines (if any)"
                },
                "driving_tips": {
                    "speed_limits": "60-120 km/h depending on road, strictly enforced",
                    "radar_cameras": "Extensive camera network, fines start from AED 300",
                    "parking": "Valet parking recommended for luxury cars (AED 30-100)",
                    "fuel_stations": "ADNOC, EPPCO, ENOC stations widely available",
                    "popular_routes": "Sheikh Zayed Road, Dubai Marina, Palm Jumeirah scenic drives"
                },
                "alternatives": {
                    "chauffeur_service": "Many companies offer driver service (+AED 200-400/day)",
                    "short_term": "Hourly rentals available for special occasions (minimum 4 hours)",
                    "experience_packages": "Track day experiences at Dubai Autodrome",
                    "photography": "Professional photoshoot packages with exotic cars"
                }
            },
            "aerial_experiences": {
                "hot_air_balloon": {
                    "info": "Hot air balloon rides offer spectacular aerial views of Dubai's desert and landmarks",
                    "top_providers": [
                        {
                            "name": "Balloon Adventures Emirates",
                            "contact": "+971 4 285 4949",
                            "website": "www.ballooning.ae",
                            "location": "Dubai Desert Conservation Reserve",
                            "price": "AED 1,200-1,500 per person",
                            "duration": "4-5 hours (1 hour flight + pickup/breakfast)",
                            "features": "Wildlife viewing, luxury breakfast, falcon demonstration",
                            "best_time": "October to April (cooler weather)"
                        },
                        {
                            "name": "Sindbad Gulf Balloons",
                            "contact": "+971 4 377 0740",
                            "website": "www.sindbadballoons.com",
                            "location": "Margham Desert",
                            "price": "AED 1,000-1,300 per person",
                            "duration": "4 hours total (45-60 minutes flight)",
                            "features": "Sunrise flights, certificate, refreshments",
                            "group_discounts": "Available for 4+ people"
                        }
                    ],
                    "flight_details": {
                        "timing": "Early morning (5:30-6:00 AM pickup) for sunrise flights",
                        "altitude": "1,000-4,000 feet above ground",
                        "weather_dependent": "Flights cancelled in high winds or rain",
                        "capacity": "8-20 passengers per basket",
                        "age_restrictions": "Children 5+ years, height restrictions apply"
                    }
                },
                "helicopter_tours": {
                    "info": "Helicopter tours provide stunning aerial views of Dubai's iconic skyline and landmarks",
                    "providers": [
                        {
                            "name": "HeliDubai",
                            "contact": "+971 4 370 9009",
                            "website": "www.helidubai.com",
                            "location": "Dubai Police Academy Helipad",
                            "tours": {
                                "heritage_tour": "12 minutes - AED 645 per person",
                                "city_tour": "17 minutes - AED 895 per person",
                                "grand_tour": "25 minutes - AED 1,195 per person"
                            },
                            "highlights": "Burj Khalifa, Palm Jumeirah, Burj Al Arab, Dubai Marina"
                        },
                        {
                            "name": "Falcon Helicopter Tours",
                            "contact": "+971 55 626 9999",
                            "location": "Al Maktoum Airport",
                            "tours": {
                                "city_skyline": "15 minutes - AED 750 per person",
                                "palm_and_marina": "20 minutes - AED 950 per person",
                                "ultimate_dubai": "30 minutes - AED 1,350 per person"
                            },
                            "features": "Professional photography, luxury helicopters"
                        }
                    ]
                },
                "seaplane_tours": {
                    "info": "Seaplane flights offer unique water takeoffs and coastal views",
                    "provider": {
                        "name": "Seawings",
                        "contact": "+971 4 807 0708",
                        "website": "www.seawings.ae",
                        "location": "Dubai Creek and Jebel Ali",
                        "tours": {
                            "creek_tour": "25 minutes - AED 1,650 per person",
                            "coastal_tour": "40 minutes - AED 2,195 per person"
                        },
                        "features": "Water takeoff/landing, aerial photography, refreshments"
                    }
                },
                "skydiving": {
                    "info": "Tandem skydiving with views of Palm Jumeirah and Dubai Marina",
                    "provider": {
                        "name": "Skydive Dubai",
                        "contact": "+971 4 377 8888",
                        "website": "www.skydivedubai.ae",
                        "locations": ["Palm Jumeirah", "Dubai Desert"],
                        "prices": {
                            "palm_jump": "AED 2,199 per person",
                            "desert_jump": "AED 1,999 per person"
                        },
                        "requirements": "18+ years, weight limits apply, medical clearance needed"
                    }
                },
                "booking_tips": {
                    "advance_booking": "Book 2-7 days in advance, especially during peak season",
                    "weather_cancellations": "Full refund or reschedule if cancelled due to weather",
                    "weight_restrictions": "Most activities have weight limits (check with provider)",
                    "photography": "Professional photo/video packages available for extra cost",
                    "group_bookings": "Discounts available for larger groups",
                    "best_months": "October to April for optimal weather conditions"
                },
                "safety_standards": {
                    "certifications": "All operators follow UAE aviation safety standards",
                    "insurance": "Comprehensive insurance included in most packages",
                    "equipment": "Regular maintenance and safety checks",
                    "briefings": "Mandatory safety briefings before all flights"
                }
            },
            "marriage_services": {
                "legal_requirements": {
                    "info": "Marriage in Dubai requires specific documentation and procedures depending on nationality and religion",
                    "general_requirements": [
                        "Valid passport and UAE residence visa (if applicable)",
                        "No objection certificate from home country embassy",
                        "Medical fitness certificate from approved clinic",
                        "Passport-size photographs (white background)",
                        "Birth certificates (translated and attested)",
                        "Divorce decree (if previously married, translated and attested)"
                    ],
                    "age_requirements": "Male: 18+ years, Female: 18+ years (parental consent if under 21)"
                },
                "marriage_types": {
                    "civil_marriage": {
                        "venue": "Dubai Courts or Dubai Municipality",
                        "contact": "+971 4 608 8888 (Dubai Courts)",
                        "requirements": "Non-Muslim expatriates only",
                        "process": "Submit documents → Medical test → Court appointment → Ceremony",
                        "cost": "AED 1,000-2,000 for fees and documentation",
                        "duration": "2-4 weeks processing time"
                    },
                    "religious_marriage": {
                        "muslim_marriage": {
                            "venue": "Dubai Courts Islamic Section",
                            "contact": "+971 4 608 8888",
                            "requirements": "At least one party must be Muslim",
                            "process": "Islamic marriage contract (Nikah)",
                            "witnesses": "Two male witnesses required"
                        },
                        "christian_marriage": {
                            "venues": ["St. Mary's Catholic Church", "Union Church of Dubai"],
                            "contact": "+971 4 337 0247 (St. Mary's)",
                            "requirements": "Church membership or approval required",
                            "pre_marriage": "Pre-marriage counseling sessions"
                        }
                    }
                },
                "documentation_process": {
                    "embassy_procedures": {
                        "info": "Most embassies require appointments for no objection certificates",
                        "common_embassies": {
                            "us_consulate": "+971 4 309 4000",
                            "uk_consulate": "+971 4 309 4444",
                            "indian_consulate": "+971 4 397 1222",
                            "canadian_consulate": "+971 4 404 8444"
                        },
                        "processing_time": "7-15 days for embassy documentation"
                    },
                    "medical_certificates": {
                        "approved_clinics": [
                            "Emirates Hospital (+971 4 349 6666)",
                            "Dubai Hospital (+971 4 219 5000)",
                            "Mediclinic City Hospital (+971 4 435 9999)"
                        ],
                        "tests_required": "Blood tests, general health check",
                        "cost": "AED 200-500 per person",
                        "validity": "3 months from issue date"
                    }
                },
                "wedding_venues": {
                    "luxury_hotels": [
                        {
                            "name": "Burj Al Arab",
                            "contact": "+971 4 301 7777",
                            "packages": "AED 50,000-200,000+",
                            "features": "Iconic location, helicopter arrival, luxury suites"
                        },
                        {
                            "name": "Atlantis The Palm",
                            "contact": "+971 4 426 2000",
                            "packages": "AED 30,000-150,000",
                            "features": "Underwater chapel, beach ceremonies, aquarium venue"
                        },
                        {
                            "name": "Jumeirah Beach Hotel",
                            "contact": "+971 4 348 0000",
                            "packages": "AED 25,000-100,000",
                            "features": "Beach weddings, garden ceremonies, Burj Al Arab views"
                        }
                    ],
                    "budget_options": [
                        {
                            "name": "JA Beach Hotel",
                            "contact": "+971 4 814 5555",
                            "packages": "AED 15,000-50,000",
                            "features": "Beach ceremonies, garden venues"
                        },
                        {
                            "name": "Desert Palm Dubai",
                            "contact": "+971 4 323 8888",
                            "packages": "AED 20,000-60,000",
                            "features": "Polo club setting, outdoor ceremonies"
                        }
                    ],
                    "unique_venues": [
                        {
                            "name": "Dubai Aquarium",
                            "contact": "+971 4 448 5200",
                            "packages": "AED 40,000-80,000",
                            "features": "Underwater tunnel ceremony"
                        },
                        {
                            "name": "Desert Safari Wedding",
                            "contact": "+971 50 123 4567",
                            "packages": "AED 10,000-30,000",
                            "features": "Bedouin-style ceremony, camel arrivals"
                        }
                    ]
                },
                "planning_services": {
                    "wedding_planners": [
                        {
                            "name": "Blush Wedding & Event Planning",
                            "contact": "+971 50 658 8065",
                            "specialties": "Luxury weddings, destination planning"
                        },
                        {
                            "name": "White Dove Wedding Planning",
                            "contact": "+971 55 639 1949",
                            "specialties": "Cultural weddings, budget planning"
                        }
                    ],
                    "photography": "AED 3,000-15,000 for professional wedding photography",
                    "catering": "AED 150-500 per person depending on venue and menu"
                },
                "important_notes": {
                    "ramadan_restrictions": "Limited ceremony options during Ramadan",
                    "cultural_sensitivity": "Respect local customs and dress codes",
                    "alcohol_service": "Only available at licensed venues",
                    "music_restrictions": "Check venue policies for live music and dancing",
                    "guest_capacity": "Venue capacity varies from 50-500+ guests"
                }
            },
            "marine_activities": {
                "cruise_options": {
                    "international_cruises": {
                        "info": "Dubai serves as a major cruise hub for Arabian Gulf and Indian Ocean itineraries",
                        "cruise_terminals": {
                            "port_rashid": {
                                "location": "Near Dubai Creek, Bur Dubai",
                                "facilities": "Modern terminal with shopping, dining, customs",
                                "major_lines": ["MSC Cruises", "Costa Cruises", "AIDA Cruises"]
                            },
                            "dubai_harbour": {
                                "location": "Dubai Marina area",
                                "facilities": "New luxury terminal opened 2021",
                                "major_lines": ["Royal Caribbean", "Celebrity Cruises"]
                            }
                        },
                        "popular_itineraries": {
                            "arabian_gulf": {
                                "duration": "7-14 days",
                                "destinations": "Qatar, Bahrain, Kuwait, Oman",
                                "best_season": "October to April",
                                "prices": "From AED 2,500-8,000 per person"
                            },
                            "india_mumbai": {
                                "duration": "7-10 days",
                                "destinations": "Mumbai, Goa, Cochin",
                                "frequency": "Weekly departures peak season",
                                "prices": "From AED 3,000-10,000 per person"
                            }
                        }
                    },
                    "local_cruise_experiences": {
                        "dhow_cruises": {
                            "dubai_creek": {
                                "operators": ["Bateaux Dubai", "Al Mansour Dhow"],
                                "contact": "+971 4 814 5553 (Bateaux)",
                                "duration": "2-3 hours",
                                "prices": "AED 120-300 per person",
                                "features": "Traditional dinner, live entertainment, creek views"
                            },
                            "dubai_marina": {
                                "operators": ["Xclusive Yachts", "Dubai Marina Yacht Club"],
                                "contact": "+971 4 445 9727 (Xclusive)",
                                "duration": "2-4 hours",
                                "prices": "AED 150-400 per person",
                                "features": "Modern marina views, international buffet"
                            }
                        },
                        "yacht_charters": {
                            "luxury_providers": [
                                {
                                    "name": "Xclusive Yachts",
                                    "contact": "+971 4 445 9727",
                                    "website": "www.xclusive.ae",
                                    "fleet": "50-200 foot yachts",
                                    "prices": "AED 500-3000 per hour",
                                    "features": "Professional crew, catering, water sports"
                                },
                                {
                                    "name": "Le Yacht",
                                    "contact": "+971 4 399 5919",
                                    "fleet": "Luxury motor yachts, sailing yachts",
                                    "prices": "AED 800-5000 per hour",
                                    "features": "Premium service, gourmet dining"
                                }
                            ]
                        }
                    }
                },
                "booking_information": {
                    "international_cruises": {
                        "booking_agents": [
                            {
                                "name": "Dnata Travel",
                                "contact": "+971 4 224 8888",
                                "services": "Full cruise packages, visa assistance"
                            },
                            {
                                "name": "Al Rostamani Travel",
                                "contact": "+971 4 282 0808",
                                "services": "Group bookings, shore excursions"
                            }
                        ],
                        "best_time": "November to March for optimal weather",
                        "advance_booking": "3-6 months recommended for better rates",
                        "documentation": "Valid passport, cruise visa if required"
                    },
                    "local_cruises": {
                        "booking_methods": "Direct with operators, hotel concierge, online platforms",
                        "advance_booking": "24-48 hours recommended, especially weekends",
                        "cancellation": "Most operators offer 24-hour cancellation",
                        "group_discounts": "Available for 10+ people"
                    }
                },
                "cruise_preparation": {
                    "what_to_bring": [
                        "Sunscreen and sunglasses for outdoor decks",
                        "Light jacket for evening cruises",
                        "Camera for scenic views",
                        "Comfortable shoes for walking on deck"
                    ],
                    "dress_codes": {
                        "dhow_cruises": "Smart casual, no shorts for dinner cruises",
                        "yacht_charters": "Resort casual, swimwear welcome",
                        "international_cruises": "Formal nights, casual daywear"
                    },
                    "health_considerations": {
                        "sea_sickness": "Calm waters in Arabian Gulf, motion sickness rare",
                        "sun_protection": "Essential due to strong desert sun reflection",
                        "hydration": "Stay hydrated, especially during day cruises"
                    }
                },
                "special_experiences": {
                    "sunset_cruises": "Most popular timing, spectacular views",
                    "fishing_trips": "Deep sea fishing available from Dubai Marina",
                    "swimming_stops": "Some yacht charters include swimming/snorkeling",
                    "event_cruises": "Birthday parties, corporate events, weddings at sea"
                },
                "fishing_activities": {
                    "deep_sea_fishing": {
                        "info": "Dubai offers excellent deep sea fishing in the Arabian Gulf with various fish species",
                        "providers": [
                            {
                                "name": "Al Boom Marine",
                                "contact": "+971 4 399 3345",
                                "location": "Dubai Marina",
                                "prices": "AED 400-800 per person (4-8 hours)",
                                "features": "Professional equipment, bait, refreshments included"
                            },
                            {
                                "name": "Cayan Fishing",
                                "contact": "+971 50 454 8585",
                                "location": "Dubai Marina",
                                "prices": "AED 350-600 per person",
                                "features": "Experienced guides, fish cleaning service"
                            },
                            {
                                "name": "Dubai Fishing Trips",
                                "contact": "+971 55 123 7890",
                                "location": "Jumeirah Fishing Harbour",
                                "prices": "AED 300-500 per person",
                                "features": "Budget-friendly, group bookings"
                            }
                        ],
                        "fish_species": [
                            "Kingfish (best catch in Dubai waters)",
                            "Hammour (grouper - local favorite)",
                            "Tuna (seasonal - winter months)",
                            "Barracuda and snapper",
                            "Cobia and amberjack"
                        ],
                        "best_seasons": {
                            "peak_season": "October to April (cooler weather, better fishing)",
                            "summer_fishing": "Early morning trips only (5-9 AM)"
                        },
                        "trip_details": {
                            "duration": "4-8 hours (half day to full day)",
                            "group_size": "6-15 people per boat",
                            "equipment": "Rods, reels, bait, tackle included",
                            "catch_policy": "Keep your catch or catch & release"
                        }
                    },
                    "shore_fishing": {
                        "locations": [
                            "Jumeirah Beach (early morning/evening)",
                            "Dubai Marina Walk (permit required)",
                            "Al Mamzar Beach Park (AED 5 entry)",
                            "Kite Beach (popular spot)"
                        ],
                        "requirements": "No license required for recreational fishing",
                        "best_times": "Early morning (5-8 AM) or evening (5-8 PM)"
                    }
                }
            },
            "sports_venues": {
                "cricket_stadium": {
                    "name": "Dubai International Cricket Stadium",
                    "location": "Dubai Sports City",
                    "info": "Major cricket venue hosting international matches and IPL games",
                    "address": "Sports City, Dubai",
                    "capacity": "25,000 spectators",
                    "events": "International cricket, T20 leagues, domestic tournaments",
                    "nearby_hotels": {
                        "luxury": [
                            {
                                "name": "The Els Club Dubai",
                                "distance": "2km from stadium",
                                "contact": "+971 4 425 1000",
                                "features": "Golf resort, luxury rooms, multiple restaurants"
                            },
                            {
                                "name": "Arabian Ranches Golf Club",
                                "distance": "8km from stadium", 
                                "contact": "+971 4 366 8700",
                                "features": "Golf resort with accommodation, fine dining"
                            }
                        ],
                        "mid_range": [
                            {
                                "name": "Studio One Hotel",
                                "distance": "12km from stadium",
                                "contact": "+971 4 704 7777",
                                "area": "Dubai Studio City",
                                "features": "Modern hotel, good connectivity to Sports City"
                            },
                            {
                                "name": "Citymax Hotel Bur Dubai",
                                "distance": "15km from stadium",
                                "contact": "+971 4 704 8888",
                                "features": "Budget-friendly, easy metro access"
                            }
                        ],
                        "budget": [
                            {
                                "name": "Rove Dubai Marina",
                                "distance": "18km from stadium",
                                "contact": "+971 4 703 8777",
                                "features": "Trendy hotel, good value, metro access"
                            },
                            {
                                "name": "Premier Inn Dubai Silicon Oasis",
                                "distance": "20km from stadium",
                                "contact": "+971 4 511 4444",
                                "features": "Reliable chain, good rates, family-friendly"
                            }
                        ]
                    },
                    "transportation": {
                        "car": "30-45 minutes from city center, taxi 80-120 AED",
                        "metro_bus": "Take metro to UAE Exchange, then bus F55 to Sports City",
                        "ride_sharing": "Uber/Careem available, 60-100 AED from Downtown",
                        "parking": "Free parking available at the stadium"
                    }
                },
                "other_venues": {
                    "dubai_sports_city": "Golf courses, football academy, residential area",
                    "al_nasr_sports_club": "Multi-sport facility in Oud Metha",
                    "hamdan_sports_complex": "Swimming and athletics in Al Nadda"
                }
            },
            "theme_parks": {
                "img_worlds": {
                    "name": "IMG Worlds of Adventure",
                    "location": "City of Arabia, Dubailand",
                    "info": "World's largest indoor theme park with Marvel, Cartoon Network zones",
                    "address": "Sheikh Mohammed Bin Zayed Road, City of Arabia",
                    "contact": "+971 4 403 8888",
                    "website": "www.imgworlds.com",
                    "zones": ["Marvel", "Cartoon Network", "Lost Valley", "IMG Boulevard"],
                    "nearby_hotels": {
                        "luxury": [
                            {
                                "name": "Rove City Centre",
                                "distance": "8km from IMG",
                                "contact": "+971 4 703 8777",
                                "features": "Modern hotel, direct mall access"
                            },
                            {
                                "name": "Pullman Dubai Creek City Centre",
                                "distance": "12km from IMG",
                                "contact": "+971 4 702 1234",
                                "features": "5-star hotel, shopping mall attached"
                            }
                        ],
                        "mid_range": [
                            {
                                "name": "Premier Inn Dubai International City",
                                "distance": "5km from IMG",
                                "contact": "+971 4 511 4444",
                                "features": "Budget-friendly, good location for theme parks"
                            },
                            {
                                "name": "Citymax Hotel Bur Dubai",
                                "distance": "15km from IMG",
                                "contact": "+971 4 704 8888",
                                "features": "Central location, metro access"
                            }
                        ],
                        "budget": [
                            {
                                "name": "OYO Hotels near Dragon Mart",
                                "distance": "3km from IMG",
                                "contact": "Book via OYO app",
                                "features": "Very budget-friendly, close to International City"
                            }
                        ]
                    },
                    "transportation": {
                        "car": "25-35 minutes from Downtown, free parking available",
                        "taxi": "60-90 AED from Downtown Dubai",
                        "metro_bus": "Take metro to Rashidiya, then taxi (20 AED)",
                        "shuttle": "Some hotels provide shuttle service - ask when booking"
                    }
                }
            },
            "water_parks": {
                "aquaventure": {
                    "name": "Aquaventure Waterpark",
                    "location": "Atlantis The Palm, Palm Jumeirah",
                    "info": "World-class waterpark with record-breaking slides",
                    "contact": "+971 4 426 2000",
                    "website": "www.atlantis.com/dubai",
                    "timings": "Daily 10:00 AM - 6:00 PM (extended hours in summer)",
                    "pricing": {
                        "adults": "AED 320 (peak season), AED 280 (off-peak)",
                        "children": "AED 260 (3-11 years), Free (under 3)",
                        "residents": "AED 240 adults, AED 200 children (with Emirates ID)",
                        "packages": "Atlantis hotel guests get discounted rates"
                    },
                    "features": ["Leap of Faith slide", "Shark Lagoon", "Private beaches"],
                    "nearby_hotels": [
                        {
                            "name": "Atlantis The Palm",
                            "distance": "On-site (waterpark included for guests)",
                            "contact": "+971 4 426 2000",
                            "features": "Luxury resort, direct waterpark access"
                        },
                        {
                            "name": "FIVE Palm Jumeirah",
                            "distance": "2km from Aquaventure",
                            "contact": "+971 4 455 9999",
                            "features": "Luxury hotel, beach access, shuttle to Atlantis"
                        },
                        {
                            "name": "Rixos The Palm Dubai",
                            "distance": "3km from Aquaventure",
                            "contact": "+971 4 457 0000",
                            "features": "All-inclusive option, private beach"
                        }
                    ]
                },
                "wild_wadi": {
                    "name": "Wild Wadi Waterpark",
                    "location": "Jumeirah Beach, next to Burj Al Arab",
                    "info": "Family-friendly waterpark with Arabian adventure theme",
                    "contact": "+971 4 348 4444",
                    "website": "www.wildwadi.com",
                    "timings": "Daily 10:00 AM - 6:00 PM (until 7:00 PM in summer)",
                    "pricing": {
                        "adults": "AED 336 (peak season), AED 295 (off-peak)",
                        "children": "AED 280 (3-11 years), Free (under 3)",
                        "residents": "AED 250 adults, AED 210 children (with Emirates ID)",
                        "packages": "Jumeirah hotel guests get free access"
                    },
                    "features": ["Flowrider surfing", "Lazy river", "Family slides"],
                    "nearby_hotels": [
                        {
                            "name": "Jumeirah Beach Hotel",
                            "distance": "Adjacent (free access for guests)",
                            "contact": "+971 4 348 0000",
                            "features": "Beach resort, complimentary waterpark access"
                        },
                        {
                            "name": "Burj Al Arab",
                            "distance": "200m from Wild Wadi",
                            "contact": "+971 4 301 7777",
                            "features": "Ultra-luxury, iconic sail-shaped hotel"
                        },
                        {
                            "name": "Jumeirah Al Naseem",
                            "distance": "500m from Wild Wadi",
                            "contact": "+971 4 275 2525",
                            "features": "Modern beachfront resort"
                        }
                    ]
                },
                "laguna_waterpark": {
                    "name": "Laguna Waterpark",
                    "location": "La Mer Beach",
                    "info": "Boutique waterpark with premium beach club vibes",
                    "contact": "+971 4 584 7777",
                    "website": "www.lagunadubai.com",
                    "timings": "Daily 10:00 AM - 7:00 PM (until 8:00 PM weekends)",
                    "pricing": {
                        "adults": "AED 195 (weekdays), AED 225 (weekends)",
                        "children": "AED 165 (3-11 years), Free (under 3)",
                        "cabana_rental": "AED 500-1200 per day (varies by size)",
                        "residents": "AED 155 adults, AED 135 children (with Emirates ID)"
                    },
                    "features": ["Infinity pool", "Private cabanas", "Beach access"],
                    "nearby_hotels": [
                        {
                            "name": "Nikki Beach Resort & Spa",
                            "distance": "At La Mer (walking distance)",
                            "contact": "+971 4 376 6162",
                            "features": "Beachfront luxury, adult-oriented"
                        },
                        {
                            "name": "Rove La Mer Beach",
                            "distance": "At La Mer (direct access)",
                            "contact": "+971 4 703 8777",
                            "features": "Hip hotel, rooftop pool, beach access"
                        }
                    ]
                },
                "yas_waterworld": {
                    "name": "Yas Waterworld",
                    "location": "Yas Island, Abu Dhabi (popular day trip from Dubai)",
                    "info": "Emirati-themed waterpark with over 40 rides and attractions",
                    "contact": "+971 2 414 2000",
                    "website": "www.yaswaterworld.com",
                    "timings": "Daily 10:00 AM - 6:00 PM (seasonal variations)",
                    "pricing": {
                        "adults": "AED 350 (peak season), AED 295 (off-peak)",
                        "children": "AED 280 (3-11 years), Free (under 3)",
                        "combo_tickets": "Available with other Yas Island attractions",
                        "transport_from_dubai": "AED 150-200 via tour operators"
                    },
                    "features": ["Dawwama hydromagnetic tornado", "Pearl diving experiences", "43+ rides"],
                    "distance_from_dubai": "130km (1.5 hours drive)"
                },
                "splash_pad": {
                    "name": "Splash Pad",
                    "location": "Jumeirah Beach Residence (JBR)",
                    "info": "Family-friendly water play area designed for younger children",
                    "contact": "+971 4 424 7424",
                    "timings": "Daily 10:00 AM - 8:00 PM (weather permitting)",
                    "pricing": {
                        "entry": "AED 85 per child (includes play session)",
                        "adults": "Free entry for supervising adults",
                        "packages": "Birthday party packages available from AED 300",
                        "age_range": "Designed for children 2-12 years"
                    },
                    "features": ["Interactive water games", "Safe shallow areas", "Beach proximity"],
                    "target_audience": "Families with young children"
                },
                "transportation_tips": {
                    "aquaventure": "Monorail from Gateway Station, taxi from Marina 30-40 AED",
                    "wild_wadi": "Metro to Mall of the Emirates + taxi 15 AED, or direct taxi 40-60 AED",
                    "laguna": "Taxi most convenient, 25-35 AED from Downtown, free parking at La Mer"
                }
            },
            "emergency_services": {
                "lost_passport": {
                    "immediate_steps": [
                        "1. Report to Dubai Police immediately - call 999 or visit nearest station",
                        "2. Get a police report number for the lost passport",
                        "3. Contact your embassy/consulate immediately",
                        "4. Apply for emergency travel document or new passport",
                        "5. Notify your airline if you have upcoming flights"
                    ],
                    "embassies_locations": {
                        "us_consulate": "Dubai World Trade Centre, Sheikh Zayed Road",
                        "uk_consulate": "Al Seef Road, Bur Dubai",
                        "australian_consulate": "Level 25, Al Fattan Currency House",
                        "canadian_consulate": "Jumeirah Emirates Towers"
                    },
                    "required_documents": [
                        "Police report of lost passport",
                        "Copy of passport if available",
                        "Passport photos",
                        "Proof of travel plans",
                        "ID from home country if available"
                    ],
                    "costs": "Emergency passport: varies by nationality (USD 110-200 typical)",
                    "processing_time": "Emergency travel documents: 1-3 business days"
                },
                "general_emergency": {
                    "police": "999",
                    "ambulance": "999",
                    "fire": "997",
                    "tourist_police": "800 4888",
                    "dubai_municipality": "800 900"
                },
                "medical_emergency": {
                    "hospitals": [
                        "Dubai Hospital - Government hospital in Deira",
                        "Emirates Hospital - Jumeirah",
                        "Mediclinic City Hospital - Dubai Healthcare City",
                        "American Hospital - Oud Metha"
                    ],
                    "pharmacies": "Available 24/7 at major malls and hospitals",
                    "insurance": "Travel insurance recommended for tourists"
                }
            },
            "government_services": {
                "visa_2025_updates": {
                    "new_90_day_sponsor_free": {
                        "fee": "AED 600 (no local sponsor required)",
                        "validity": "90 days from entry with multiple entries",
                        "target": "Tourists, job seekers, business visitors",
                        "application": "smart.gdrfad.gov.ae or GDRFA Dubai App"
                    },
                    "updated_tourist_fees": {
                        "30_day_single": "AED 210 (AED 200 + 5% VAT)",
                        "60_day_single": "AED 315 (AED 300 + 5% VAT)",
                        "5_year_multi": "Available through GDRFA portal"
                    },
                    "overstay_penalties": "AED 100/day for tourist visas + AED 200 exit fee",
                    "processing": "24/7 digital services, 48hr standard processing"
                },
                "visa": "Tourist visas available on arrival for many nationalities",
                "emirates_id": "Required for all residents", 
                "driving_license": "Can be obtained with valid residence visa",
                "business_setup": "Free zones available for 100% foreign ownership"
            },
            "social_media_hotspots": {
                "most_instagrammable": {
                    "burj_khalifa": {
                        "best_spots": "Dubai Mall fountain area, Dubai Frame viewing windows",
                        "timing": "Sunset for golden hour shots, night for LED light shows",
                        "hashtags": ["#burjkhalifa", "#visitdubai", "#downtowndubai"]
                    },
                    "dubai_frame": {
                        "feature": "Frames city skyline through viewing windows",
                        "timing": "Golden hour for best contrast",
                        "instagram_tip": "Capture both old and new Dubai in single frame"
                    },
                    "la_mer_beach": {
                        "features": "Colorful beach huts, street art, graffiti walls",
                        "best_angles": "Against water backdrop with art installations",
                        "accessibility": "Easy public transport access"
                    },
                    "madinat_jumeirah": {
                        "style": "Arabian architecture with waterways",
                        "timing": "Evening for beautiful lighting on traditional buildings",
                        "unique_shots": "Traditional abra boats in waterways"
                    },
                    "dubai_design_district": {
                        "features": "Modern art installations, creative sculptures",
                        "target_audience": "Art and design enthusiasts",
                        "changing_displays": "Rotating art exhibitions and installations"
                    },
                    "dubai_miracle_garden": {
                        "season": "October to April only",
                        "features": "Flower sculptures, themed displays",
                        "instagram_appeal": "Colorful floral backdrops and unique structures"
                    }
                },
                "trending_hashtags_2025": {
                    "primary": ["#visitdubai", "#mydubai", "#dubailife", "#uae", "#dxb"],
                    "attractions": ["#burjkhalifa", "#palmjumeirah", "#dubaimall", "#atlantisdubai"],
                    "lifestyle": ["#dubailuxury", "#dubainightlife", "#dubaitourism", "#dubaiinstagram"],
                    "areas": ["#downtowndubai", "#dubaimarina", "#jbrdubai", "#businessbaydubai"]
                }
            },
            "stopover_experiences": {
                "layover_packages": {
                    "12_hours": {
                        "highlights": ["Burj Khalifa visit", "Dubai Mall", "Traditional souk experience"],
                        "transport": "Metro from airport directly to attractions",
                        "budget_tip": "$25 challenge - street food, public transport, free attractions"
                    },
                    "24_hours": {
                        "highlights": ["Desert safari", "Beach time", "Downtown exploration", "Traditional dinner"],
                        "celebrity_route": "Following Martin Lawrence 24-hour Dubai experience",
                        "logistics": "Store luggage at airport, use metro for city access"
                    },
                    "48_hours": {
                        "highlights": ["Full city tour", "Adventure activities", "Cultural experiences", "Luxury dining"],
                        "inspiration": "Sam Kolder birthday trip itinerary",
                        "accommodation": "Airport hotels or downtown for convenience"
                    },
                    "72_hours": {
                        "highlights": ["Complete Dubai experience", "Day trips to other emirates", "Shopping festivals"],
                        "celebrity_inspiration": "K-Pop star SUHO 72-hour comprehensive tour",
                        "seasonal_activities": "Adjust based on summer/winter season"
                    }
                },
                "budget_challenges": {
                    "25_dollar_12_hours": {
                        "transport": "Metro day pass (AED 22/$6)",
                        "food": "Local street food and affordable cafes",
                        "attractions": "Free attractions like Dubai Fountain, beaches, souks",
                        "shopping": "Window shopping in malls with free AC and WiFi"
                    }
                }
            },
            "music_arts_scene": {
                "live_music_venues": {
                    "featured_locations": {
                        "aya_universe": "Immersive art and music experiences",
                        "madinat_jumeirah": "Traditional and contemporary performances",
                        "sand_sherpa": "Desert music experiences"
                    },
                    "celebrity_performances": {
                        "international_artists": ["David Guetta", "Hans Zimmer"],
                        "music_tourism": "Dubai attracts world-class performers year-round"
                    }
                },
                "cultural_districts": {
                    "alserkal_avenue": {
                        "description": "Dubai's premier arts and culture district",
                        "features": ["Contemporary art galleries", "Creative spaces", "Artisan cafes", "Cultural events"],
                        "location": "Al Quoz industrial area",
                        "best_for": "Art enthusiasts, creative professionals, cultural tourists"
                    }
                }
            },
            "vacation_rentals": {
                "info": "Dubai offers diverse vacation rental options from luxury villas to budget apartments",
                "major_companies": {
                    "signature_villas": {
                        "phone": "+971 4 420 0737",
                        "website": "www.signaturevillas.ae",
                        "email": "info@signaturevillas.ae",
                        "specialties": "Luxury villas on Palm Jumeirah, private pools, beach access"
                    },
                    "vacation_bay": {
                        "phone": "+971 4 240 8288",
                        "website": "www.vacationbay.com",
                        "email": "info@vacationbay.com",
                        "specialties": "Serviced apartments, Dubai Marina, Downtown Dubai"
                    },
                    "keyone_homes": {
                        "phone": "+971 4 447 1777",
                        "website": "www.keyonehomes.com",
                        "email": "reservations@keyonehomes.com",
                        "specialties": "Premium serviced apartments, concierge services"
                    },
                    "dubai_holiday_homes": {
                        "phone": "+971 4 423 8000",
                        "website": "www.dubaihomes.com",
                        "email": "bookings@dubaihomes.com",
                        "specialties": "Wide range from budget to luxury across Dubai"
                    }
                },
                "booking_platforms": {
                    "airbnb": "www.airbnb.com - wide selection, read reviews carefully",
                    "vrbo": "www.vrbo.com - family-friendly vacation rentals",
                    "booking_com": "www.booking.com - apartments and holiday homes",
                    "agoda": "www.agoda.com - competitive rates in Asia region"
                },
                "popular_areas": {
                    "palm_jumeirah": "Luxury villas and apartments, beach access, AED 800-5000/night",
                    "dubai_marina": "High-rise apartments, waterfront views, AED 400-2000/night",
                    "downtown_dubai": "Modern apartments, Burj Khalifa proximity, AED 500-3000/night",
                    "jbr": "Beach apartments, family-friendly, AED 600-2500/night",
                    "business_bay": "Business district, canal views, AED 300-1500/night"
                },
                "booking_tips": [
                    "Book 2-3 months ahead for peak season (Nov-Mar)",
                    "Verify security deposit requirements",
                    "Check cancellation policies carefully",
                    "Confirm what's included (utilities, Wi-Fi, cleaning)",
                    "Ask about parking availability",
                    "Get contact details for property manager"
                ]
            },
            "areas": {
                "downtown": "Home to Burj Khalifa, Dubai Mall, and Dubai Fountain",
                "marina": "Modern waterfront living with beaches and dining",
                "jbr": "Beach destination with The Beach and The Walk",
                "deira": "Traditional Dubai with souks and heritage sites",
                "jumeirah": "Upscale residential area with beaches and hotels"
            },
            "safety": {
                "info": "Dubai is one of the safest cities in the world with very low crime rates",
                "women_safety": "Dubai is extremely safe for women, including solo female travelers",
                "general_safety": "Very safe for tourists and residents, with efficient police and security",
                "emergency_numbers": "Police: 999, Tourist Police: 800 4888",
                "cultural_respect": "Dress modestly in public areas, especially outside beach/pool areas",
                "areas_to_avoid": "Dubai has no dangerous areas, but avoid excessive drinking in public",
                "transportation_safety": "All public transport and taxis are safe, including for women traveling alone",
                "tips": [
                    "Dubai has 24/7 security and surveillance in most areas",
                    "Women can travel alone safely at any time of day",
                    "Respect local customs and dress codes",
                    "Keep emergency numbers handy",
                    "Use official taxis or ride-sharing apps"
                ]
            },
            "language": {
                "info": "English is widely spoken in Dubai and is the primary business language",
                "official_language": "Arabic is the official language, but English is extensively used",
                "tourist_friendly": "Dubai is very English-friendly for tourists and residents",
                "common_languages": ["English", "Arabic", "Hindi", "Urdu", "Tagalog", "French"],
                "business_language": "English is the main business and service language",
                "signage": "Most signs are in both Arabic and English",
                "services": "All tourist services, hotels, restaurants, and attractions operate in English",
                "tips": [
                    "English is sufficient for all tourist activities",
                    "Hotel staff and tour guides speak excellent English", 
                    "Restaurant menus are available in English",
                    "Transportation apps and services are in English",
                    "Learning basic Arabic phrases is appreciated but not necessary"
                ]
            },
            "weather": {
                "info": "Dubai has a desert climate with hot summers and warm winters",
                "best_time_to_visit": "November to March (cooler weather, 20-30°C)",
                "summer_months": "April to October (very hot, 35-45°C)",
                "winter_months": "December to February (pleasant, 15-25°C)",
                "rainfall": "Minimal rainfall, mostly in winter months",
                "humidity": "High humidity especially in summer (60-90%)",
                "clothing_tips": [
                    "Light, breathable fabrics in summer",
                    "Modest clothing required in public areas",
                    "Light jacket for winter evenings",
                    "Comfortable walking shoes",
                    "Sun protection essential (hat, sunglasses, sunscreen)"
                ]
            },
            "culture": {
                "info": "Dubai blends traditional Emirati culture with international influences",
                "religion": "Islam is the official religion, with tolerance for other faiths",
                "language": "Arabic official, English widely spoken",
                "customs": [
                    "Dress modestly, especially in traditional areas",
                    "Remove shoes when entering mosques or homes",
                    "Use right hand for greetings and eating",
                    "Respect prayer times and Ramadan customs",
                    "Public displays of affection should be minimal"
                ],
                "etiquette": [
                    "Friday is the holy day (like Sunday in Western countries)",
                    "Alcohol only in licensed venues",
                    "Photography of people requires permission",
                    "Tipping is customary (10-15%)"
                ],
                "ramadan": "During Ramadan, eating/drinking in public during daylight is restricted"
            },
            "budget": {
                "info": "Dubai can cater to all budget levels from luxury to budget-friendly",
                "daily_costs": {
                    "budget": "AED 200-400 per day (food, transport, basic activities)",
                    "mid_range": "AED 500-1000 per day (comfortable dining, attractions)",
                    "luxury": "AED 1500+ per day (fine dining, premium experiences)"
                },
                "meal_costs": {
                    "street_food": "AED 15-30",
                    "casual_dining": "AED 50-100",
                    "fine_dining": "AED 200-500+"
                },
                "attraction_costs": {
                    "burj_khalifa": "AED 149-500 (depending on level)",
                    "desert_safari": "AED 150-300",
                    "dubai_mall_aquarium": "AED 120",
                    "museums": "AED 15-25"
                },
                "money_tips": [
                    "AED (Dirham) is the local currency",
                    "Credit cards widely accepted",
                    "ATMs available everywhere",
                    "Haggling acceptable in souks",
                    "Tipping: 10-15% in restaurants, AED 5-10 for services"
                ]
            },
            "families": {
                "info": "Dubai is very family-friendly with numerous activities for children",
                "kid_attractions": [
                    "Dubai Aquarium & Underwater Zoo",
                    "IMG Worlds of Adventure",
                    "Wild Wadi Waterpark",
                    "Dubai Miracle Garden",
                    "Global Village",
                    "KidZania",
                    "Dubai Parks and Resorts"
                ],
                "family_beaches": ["JBR Beach", "Jumeirah Beach", "La Mer", "Marina Beach"],
                "pet_friendly": {
                    "info": "Most public beaches in Dubai don't allow pets, but there are specific pet-friendly options",
                    "allowed_locations": {
                        "the_pointe_palm_jumeirah": {
                            "name": "The Pointe at Palm Jumeirah",
                            "phone": "+971 4 455 8888",
                            "website": "www.thepointe.ae",
                            "pet_policy": "Dogs allowed on leash in outdoor areas and promenade",
                            "facilities": "Pet-friendly restaurants, water bowls available",
                            "restrictions": "Must be on leash, clean up required"
                        },
                        "city_walk": {
                            "name": "City Walk",
                            "phone": "+971 4 317 3999",
                            "website": "www.citywalk.ae",
                            "pet_policy": "Dogs welcome in outdoor areas",
                            "facilities": "Pet-friendly cafes and shops",
                            "restrictions": "Leash required, designated pet areas"
                        },
                        "private_beach_clubs": {
                            "zero_gravity": {
                                "name": "Zero Gravity Beach Club",
                                "phone": "+971 4 399 0009",
                                "pet_policy": "Call ahead - sometimes allow pets in specific areas",
                                "note": "Pet policy varies, advance permission required"
                            }
                        }
                    },
                    "alternative_options": {
                        "al_warqa_pond_park": {
                            "name": "Al Warqa Pond Park",
                            "location": "Al Warqa area",
                            "features": "Dedicated off-leash dog park area",
                            "hours": "6 AM - 11 PM",
                            "cost": "Free"
                        },
                        "al_khawaneej_walk": {
                            "name": "Al Khawaneej Walk",
                            "location": "Al Khawaneej area",
                            "features": "Walking trails, pet-friendly",
                            "note": "Popular with dog owners for exercise"
                        }
                    },
                    "general_rules": [
                        "All pets must be vaccinated and have health certificates",
                        "Dogs must be on leash in public areas",
                        "Clean up after your pet is mandatory",
                        "Bring water for your pet (Dubai heat)",
                        "Check specific venue policies before visiting",
                        "Some beaches prohibit pets entirely - always confirm"
                    ],
                    "pet_services": {
                        "veterinary": "Dubai Veterinary Clinic: +971 4 337 6116",
                        "pet_supplies": "Petland: Multiple locations, +971 4 348 7733",
                        "grooming": "The Healthy Pet: +971 4 388 5570"
                    }
                },
                "nightlife": {
                    "info": "Dubai has a vibrant nightlife scene with world-class clubs and bars",
                    "clubs": {
                        "cavalli_club": {
                            "name": "Cavalli Club Dubai",
                            "location": "Fairmont Hotel, Sheikh Zayed Road",
                            "phone": "+971 4 332 5577",
                            "website": "www.cavalliclubdubai.com",
                            "music": "International DJs, house and electronic music",
                            "dress_code": "Smart elegant attire required",
                            "best_nights": "Thursday and Friday",
                            "cover_charge": "AED 200-400 depending on night",
                            "distance_from_emirates_mall": "10 minutes by car"
                        },
                        "soho_garden": {
                            "name": "Soho Garden",
                            "location": "Meydan Racecourse Grandstand",
                            "phone": "+971 4 381 7717",
                            "website": "www.sohogardendxb.com",
                            "music": "International DJs, varied genres",
                            "features": "Indoor club + outdoor garden area",
                            "dress_code": "Smart casual to elegant",
                            "best_nights": "Friday and Saturday",
                            "cover_charge": "AED 150-300",
                            "distance_from_emirates_mall": "20 minutes by car"
                        },
                        "white_dubai": {
                            "name": "White Dubai",
                            "location": "Meydan Racecourse",
                            "phone": "+971 4 381 7750",
                            "website": "www.whitedubai.com",
                            "music": "Electronic, house, international DJs",
                            "features": "Rooftop club with city views",
                            "dress_code": "Upscale dress code enforced",
                            "best_nights": "Thursday, Friday, Saturday",
                            "cover_charge": "AED 250-500"
                        },
                        "club_boudoir": {
                            "name": "Club Boudoir",
                            "location": "Dubai Marine Beach Resort & Spa",
                            "phone": "+971 4 346 1111",
                            "music": "Mixed international music",
                            "theme": "Parisian-inspired interior",
                            "dress_code": "Smart elegant",
                            "distance_from_emirates_mall": "15 minutes by car"
                        }
                    },
                    "booking_tips": [
                        "Reservations highly recommended, especially weekends",
                        "Arrive before 11 PM to avoid long queues",
                        "Dress code strictly enforced at all venues",
                        "Bring ID - minimum age 21 years",
                        "Table bookings available with minimum spend",
                        "Guest list sign-up often available online"
                    ]
                },
                "family_malls": ["Dubai Mall", "Mall of the Emirates", "City Centre Meira"],
                "tips": [
                    "Many hotels offer kids clubs and family rooms",
                    "Restaurants are very child-friendly",
                    "Public facilities have baby changing rooms",
                    "Stroller-friendly sidewalks and malls",
                    "Many attractions offer family packages"
                ]
            },
            "nightlife": {
                "info": "Dubai offers vibrant nightlife with world-class clubs, bars, and entertainment venues",
                "popular_clubs": ["WHITE Dubai", "BASE Dubai", "Soho Garden", "Zero Gravity", "Cavalli Lounge"],
                "rooftop_bars": ["CÉ LA VIE", "40 Kong", "Aer", "Eve", "Mercury Lounge"],
                "beach_clubs": ["Zero Gravity", "Nikki Beach", "Azure Beach", "Barasti"],
                "areas": {
                    "downtown": ["40 Kong", "Armani Prive", "Atmosphere"],
                    "marina": ["Zero Gravity", "Barasti", "Marina Walk venues"],
                    "jbr": ["Zero Gravity", "Beach bars", "The Walk venues"],
                    "difc": ["CÉ LA VIE", "Zuma Bar", "Buddha Bar"]
                },
                "tips": [
                    "Dress code is smart casual to formal",
                    "Many venues require reservations, especially on weekends",
                    "Alcohol is served in licensed venues only",
                    "Most clubs open after 9 PM",
                    "Friday and Saturday are the busiest nights"
                ],
                "age_restrictions": "Must be 21+ for most venues"
            },
            "hotels": {
                "info": "Dubai offers luxury hotels from beachfront resorts to city center properties",
                "family_friendly": ["Atlantis The Palm", "JA Ocean View Hotel", "Jumeirah Beach Hotel", "Le Meridien Mina Seyahi", "Ritz-Carlton Dubai"],
                "luxury": ["Burj Al Arab", "Four Seasons Resort Dubai at Jumeirah Beach", "One&Only Royal Mirage", "Palazzo Versace Dubai"],
                "business": ["JW Marriott Marquis Dubai", "Conrad Dubai", "Fairmont Dubai", "Shangri-La Hotel Dubai"],
                "beach_hotels": ["Jumeirah Beach Hotel", "Le Meridien Mina Seyahi", "Sheraton Jumeirah Beach Resort", "Hilton Dubai Jumeirah Beach"],
                "areas": {
                    "jumeirah_beach": ["Jumeirah Beach Hotel", "Four Seasons Resort Dubai", "Le Meridien Mina Seyahi", "Sheraton Jumeirah Beach Resort", "Hilton Dubai Jumeirah Beach"],
                    "palm_jumeirah": ["Atlantis The Palm", "Waldorf Astoria Dubai Palm Jumeirah", "Fairmont The Palm"],
                    "downtown": ["Address Downtown", "Armani Hotel Dubai", "Rove Downtown"],
                    "marina": ["Address Dubai Marina", "Le Royal Meridien Beach Resort & Spa", "Ritz-Carlton Dubai International Financial Centre"]
                }
            },
            "pre_trip_planning": {
                "visa_requirements": {
                    "visa_on_arrival": "Available for 90+ nationalities including US, UK, EU, Australia",
                    "duration": "30 days (extendable to 60 days)",
                    "requirements": "Valid passport (6+ months), return ticket, proof of accommodation",
                    "cost": "Free for eligible nationalities"
                },
                "best_time_to_visit": {
                    "peak_season": "November-March (cooler weather, festivals)",
                    "shoulder_season": "April-May, September-October (warm but manageable)",
                    "low_season": "June-August (very hot, indoor activities)"
                },
                "detailed_itineraries": {
                    "family_first_3days": {
                        "day1": {
                            "morning": "Dubai Aquarium & Underwater Zoo (9:00-11:30) - AED 120/adult, kids under 3 free",
                            "afternoon": "Dubai Mall + KidZania (12:00-17:00) - AED 95-145/child",
                            "evening": "Dubai Fountain show (19:00-20:00) - Free",
                            "transport": "Metro Red Line to Burj Khalifa/Dubai Mall - AED 5-8",
                            "total_cost": "AED 400-500 family of 4"
                        },
                        "day2": {
                            "morning": "Wild Wadi Waterpark (10:00-18:00) - AED 295/adult, AED 250/child",
                            "afternoon": "Continue at Wild Wadi + lunch at park",
                            "evening": "JBR Beach walk and dinner (18:30-21:00)",
                            "transport": "Taxi from hotel - AED 40-60",
                            "total_cost": "AED 800-1000 family of 4"
                        },
                        "day3": {
                            "morning": "IMG Worlds of Adventure (10:00-22:00) - AED 345/adult, AED 295/child",
                            "afternoon": "Continue at IMG Worlds (lunch included)",
                            "evening": "Return to hotel, rest",
                            "transport": "Free shuttle from Dubai Mall or taxi AED 60-80",
                            "total_cost": "AED 1000-1200 family of 4"
                        }
                    },
                    "luxury_weekend_2days": {
                        "day1": {
                            "morning": "Private helicopter tour (9:00-10:00) - AED 1500-3000",
                            "afternoon": "Burj Khalifa Level 148+125 (14:00-16:00) - AED 500",
                            "evening": "At.mosphere Restaurant dinner (19:30-22:30) - AED 800-1200",
                            "transport": "Private driver service - AED 300/day",
                            "total_cost": "AED 3100-4700 per person"
                        },
                        "day2": {
                            "morning": "Talise Spa at Burj Al Arab (9:00-13:00) - AED 1200-2000",
                            "afternoon": "Private yacht charter (14:00-18:00) - AED 3000-8000",
                            "evening": "Nathan Outlaw at Al Mahara (20:00-23:00) - AED 1000-1500",
                            "transport": "Hotel transfers included",
                            "total_cost": "AED 5200-11500 per person"
                        }
                    },
                    "culture_deep_3days": {
                        "day1": {
                            "morning": "Al Fahidi Historical District + Coffee Museum (9:00-12:00) - AED 15-25",
                            "afternoon": "Dubai Museum + Abra Creek crossing (13:00-16:00) - AED 3+1",
                            "evening": "Gold & Spice Souks exploration (17:00-20:00) - Free browsing",
                            "transport": "Metro Green Line + walking - AED 8-12",
                            "total_cost": "AED 50-75 per person"
                        },
                        "day2": {
                            "morning": "Jumeirah Mosque tour (10:00-11:30) - AED 25",
                            "afternoon": "Etihad Museum (13:00-16:00) - AED 25",
                            "evening": "Al Seef cultural district dinner (18:00-21:00) - AED 80-150",
                            "transport": "Mix of metro and taxi - AED 40-60",
                            "total_cost": "AED 170-260 per person"
                        },
                        "day3": {
                            "morning": "Saruq Al-Hadid Archaeological Museum (9:00-12:00) - AED 20",
                            "afternoon": "Al Shindagha Museum (13:00-16:00) - AED 15",
                            "evening": "Traditional Emirati dinner at Al Fanar (18:00-21:00) - AED 100-180",
                            "transport": "Metro and taxi combination - AED 30-50",
                            "total_cost": "AED 165-265 per person"
                        }
                    },
                    "beach_heavy_4days": {
                        "day1": {
                            "morning": "Kite Beach water sports (8:00-12:00) - AED 100-300",
                            "afternoon": "Beach relaxation + lunch at Salt (12:00-17:00) - AED 60-100",
                            "evening": "Sunset Beach sunset viewing (17:30-19:00) - Free",
                            "transport": "Taxi or car rental recommended - AED 80-120",
                            "total_cost": "AED 240-520 per person"
                        },
                        "day2": {
                            "morning": "JBR Beach + The Beach shopping (9:00-14:00) - Free + shopping budget",
                            "afternoon": "Ain Dubai (Dubai Eye) ride (15:00-16:00) - AED 130-250",
                            "evening": "Marina Walk dining (18:00-21:00) - AED 120-250",
                            "transport": "Metro Red Line + tram - AED 12-15",
                            "total_cost": "AED 262-515 per person + shopping"
                        },
                        "day3": {
                            "morning": "Atlantis Aquaventure (10:00-18:00) - AED 315",
                            "afternoon": "Continue at Aquaventure + Lost Chambers visit",
                            "evening": "Palm Jumeirah beach clubs (19:00-22:00) - AED 150-300",
                            "transport": "Monorail + taxi - AED 40-60",
                            "total_cost": "AED 505-675 per person"
                        },
                        "day4": {
                            "morning": "La Mer Beach + Laguna Waterpark (10:00-16:00) - AED 195",
                            "afternoon": "Beach relaxation + shopping at La Mer",
                            "evening": "Beachfront dining (18:00-21:00) - AED 100-200",
                            "transport": "Taxi recommended - AED 60-100",
                            "total_cost": "AED 355-495 per person"
                        }
                    },
                    "mall_tour_2days": {
                        "day1": {
                            "morning": "Dubai Mall exploration (10:00-14:00) - Free entry + shopping budget",
                            "afternoon": "Dubai Aquarium + Ice Rink (14:00-17:00) - AED 120+65",
                            "evening": "VR Park + dining (18:00-22:00) - AED 99-199",
                            "transport": "Metro Red Line - AED 5-8",
                            "total_cost": "AED 289-397 + shopping"
                        },
                        "day2": {
                            "morning": "Mall of the Emirates + Ski Dubai (10:00-15:00) - AED 199-499",
                            "afternoon": "Ibn Battuta Mall themed sections (16:00-19:00) - Free",
                            "evening": "City Centre Meira family entertainment (20:00-22:00) - AED 50-100",
                            "transport": "Metro Red/Green Lines - AED 12-20",
                            "total_cost": "AED 261-619 + shopping"
                        }
                    },
                    "theme_parks_3days": {
                        "day1": {
                            "morning": "IMG Worlds of Adventure (10:00-22:00) - AED 345/adult, AED 295/child",
                            "afternoon": "Continue at IMG - includes Marvel, Cartoon Network zones",
                            "evening": "Haunted Hotel experience (if brave enough!)",
                            "transport": "Free shuttle from Dubai Mall or taxi - AED 60-80",
                            "total_cost": "AED 295-345 per person"
                        },
                        "day2": {
                            "morning": "Motiongate Dubai (10:00-20:00) - AED 295",
                            "afternoon": "Continue at Motiongate - Hollywood studios, DreamWorks, Smurfs zones",
                            "evening": "Riverland Dubai dining and entertainment - AED 100-200",
                            "transport": "Dubai Metro + taxi to Dubai Parks - AED 50-80",
                            "total_cost": "AED 445-575 per person"
                        },
                        "day3": {
                            "morning": "Global Village (cultural pavilions) (16:00-24:00) - AED 25",
                            "afternoon": "Not applicable - Global Village is evening only",
                            "evening": "Continue at Global Village - shopping, dining, rides",
                            "transport": "Shuttle bus from metro stations - AED 5+metro fare",
                            "total_cost": "AED 100-200 per person including food"
                        }
                    },
                    "architecture_focus_3days": {
                        "day1": {
                            "morning": "Burj Khalifa observation decks (9:00-11:00) - AED 149-500",
                            "afternoon": "Museum of the Future (13:00-16:00) - AED 145",
                            "evening": "DIFC architecture walk + dinner (18:00-21:00) - AED 200-400",
                            "transport": "Metro Red Line between locations - AED 10-15",
                            "total_cost": "AED 504-960 per person"
                        },
                        "day2": {
                            "morning": "Burj Al Arab exterior + Jumeirah Mosque (9:00-12:00) - AED 25",
                            "afternoon": "Frame Dubai visit (14:00-16:00) - AED 52",
                            "evening": "Al Seef traditional architecture (18:00-21:00) - Free + dining",
                            "transport": "Mix of metro and taxi - AED 60-100",
                            "total_cost": "AED 137-277 + dining"
                        },
                        "day3": {
                            "morning": "Dubai Opera exterior + Downtown architecture (9:00-12:00) - Free",
                            "afternoon": "Cayan Tower + Marina architecture tour (14:00-17:00) - Free",
                            "evening": "Address Sky View observation (19:00-21:00) - AED 105",
                            "transport": "Metro Red Line + Marina Tram - AED 15-20",
                            "total_cost": "AED 120-125 + meals"
                        }
                    }
                },
                "trip_questionnaire": {
                    "essential_questions": [
                        "When are you planning to visit Dubai? (dates/month/season)",
                        "How many days will you be staying?",
                        "What's your approximate budget per person per day? (Budget: <AED 300, Mid-range: AED 300-800, Luxury: >AED 800)",
                        "What are your main interests? (Culture, Beaches, Shopping, Food, Architecture, Adventure, Family fun, Nightlife, Business)",
                        "What's your preferred pace? (Relaxed with downtime, Moderate sightseeing, Packed with activities)",
                        "Any dietary restrictions or preferences? (Vegetarian, Vegan, Halal, Gluten-free, Allergies)",
                        "Any mobility considerations? (Walking limitations, need for elevator access, stroller-friendly)"
                    ],
                    "follow_up_questions": {
                        "family": ["Ages of children?", "Need for kid-friendly restaurants?", "Preference for educational or entertainment activities?"],
                        "luxury": ["Interest in private experiences?", "Fine dining preferences?", "Spa and wellness priorities?"],
                        "budget": ["Interest in free attractions?", "Cooking facilities needed?", "Public transport comfortable?"],
                        "culture": ["Religious site visits OK?", "Traditional food experiences?", "Language learning interest?"],
                        "business": ["Need for meeting spaces?", "Networking event preferences?", "After-work entertainment style?"]
                    }
                },
                "packing_essentials": [
                    "Lightweight, breathable clothing",
                    "Modest attire for cultural sites",
                    "Strong sunscreen (SPF 50+)",
                    "Comfortable walking shoes",
                    "Light jacket for air-conditioned spaces",
                    "Sunglasses and hat",
                    "Universal power adapter",
                    "Reusable water bottle"
                ]
            },
            "budget_travel": {
                "free_attractions": [
                    "Dubai Fountain show (every 30 minutes)",
                    "JBR Beach and Marina Walk",
                    "Al Fahidi Historical District",
                    "Dubai Creek (without abra ride)",
                    "Jumeirah Public Beach",
                    "Gold and Spice Souks (browsing)"
                ],
                "cheap_eats": {
                    "street_food": ["Shawarma (AED 8-15)", "Falafel (AED 10-20)", "Manakish (AED 8-12)"],
                    "food_courts": ["Dubai Mall food court", "Mall of Emirates food court", "Ibn Battuta food court"],
                    "local_restaurants": ["Ravi Restaurant (Pakistani)", "Saravana Bhavan (Indian)", "Turkish Village"]
                },
                "money_saving_tips": [
                    "Use Nol Card for all public transport (discounted fares)",
                    "Happy hours at restaurants (usually 4-7 PM)",
                    "Free WiFi in malls and hotels",
                    "Shop during Dubai Shopping Festival for deals",
                    "Book attractions online for discounts",
                    "Stay in Deira or Bur Dubai for cheaper accommodation"
                ],
                "transport_savings": {
                    "nol_card": "AED 25 (AED 19 credit + AED 6 card fee)",
                    "day_pass": "AED 20 for unlimited metro/bus rides",
                    "walking_areas": "Marina, JBR, Downtown are very walkable"
                }
            },
            "luxury_experiences": {
                "fine_dining": [
                    "Nobu at Atlantis (Japanese, AED 400-600)",
                    "La Petite Maison (French Mediterranean, AED 300-500)",
                    "Atmosphere (World's highest restaurant, AED 500-800)",
                    "Ossiano (Underwater dining, AED 600-1000)"
                ],
                "exclusive_activities": [
                    "Private desert safari with falconry (AED 2000+)",
                    "Helicopter tours over Dubai (AED 1500-3000)",
                    "Private yacht charter (AED 3000-8000/day)",
                    "Hot air balloon over desert (AED 1200)",
                    "Private shopping tours with stylist"
                ],
                "luxury_spas": [
                    "Talise Spa at Burj Al Arab",
                    "The Spa at Four Seasons Resort",
                    "One&Only Spa",
                    "ShuiQi Spa at Atlantis"
                ],
                "vip_services": [
                    "Fast-track airport services",
                    "Private transfer services",
                    "Concierge and personal shopping",
                    "VIP access to attractions"
                ]
            },
            "emergency_info": {
                "emergency_numbers": {
                    "police": "999",
                    "ambulance": "999",
                    "fire": "997",
                    "tourist_police": "+971 4 609 6999"
                },
                "medical_facilities": [
                    "Dubai Hospital (Government)",
                    "American Hospital Dubai (Private)",
                    "Emirates Hospital (Private)",
                    "Mediclinic City Hospital"
                ],
                "embassies": {
                    "us_consulate": "+971 4 311 6000",
                    "uk_consulate": "+971 4 309 4444",
                    "embassy_location": "Most embassies located in Diplomatic Area"
                },
                "lost_documents": [
                    "Report to nearest police station",
                    "Contact your embassy/consulate",
                    "Visit immigration office for exit permit if needed",
                    "Keep copies of important documents separately"
                ],
                "heat_safety": [
                    "Drink water frequently (3-4 liters/day)",
                    "Avoid midday sun (11 AM - 4 PM)",
                    "Wear light-colored, loose clothing",
                    "Seek air conditioning regularly",
                    "Watch for heat exhaustion symptoms"
                ],
                "pharmacies": "Available 24/7 in major areas, Boots and Life pharmacies common"
            },
            "neighborhoods": {
                "downtown_dubai": {
                    "vibe": "Cosmopolitan urban center with iconic skyscrapers and luxury shopping",
                    "metro_access": "Direct Red Line access (Burj Khalifa/Dubai Mall station)",
                    "beach_distance": "15-20 minutes to nearest beach",
                    "key_attractions": ["Burj Khalifa", "Dubai Mall", "Dubai Fountain", "Dubai Opera"],
                    "accommodation_types": ["Luxury hotels", "Serviced apartments", "Business hotels"],
                    "price_range": "High (AED 800-3000/night)",
                    "best_for": ["First-time visitors", "Luxury travelers", "Shopping enthusiasts"]
                },
                "marina_jbr": {
                    "vibe": "Modern waterfront living with beaches, dining, and nightlife",
                    "metro_access": "Red Line to DAMAC + Marina Tram system",
                    "beach_distance": "Waterfront location with direct beach access",
                    "key_attractions": ["JBR Beach", "Marina Walk", "Ain Dubai", "The Beach mall"],
                    "accommodation_types": ["Beach resorts", "Marina apartments", "Boutique hotels"],
                    "price_range": "Medium-High (AED 600-2000/night)",
                    "best_for": ["Beach lovers", "Families", "Nightlife enthusiasts"]
                },
                "palm_jumeirah": {
                    "vibe": "Exclusive island resort destination with luxury accommodations",
                    "metro_access": "Red Line + Palm Monorail system",
                    "beach_distance": "Island location with private beaches",
                    "key_attractions": ["Atlantis", "Nakheel Mall", "The Pointe", "Palm Views"],
                    "accommodation_types": ["Luxury resorts", "Beachfront hotels", "Private villas"],
                    "price_range": "Very High (AED 1200-5000/night)",
                    "best_for": ["Luxury travelers", "Honeymoons", "Special occasions"]
                },
                "deira_old_dubai": {
                    "vibe": "Traditional Dubai with authentic culture, markets, and history",
                    "metro_access": "Green and Red Lines intersection",
                    "beach_distance": "20-30 minutes to beaches",
                    "key_attractions": ["Gold Souk", "Spice Souk", "Dubai Creek", "Al Fahidi District"],
                    "accommodation_types": ["Budget hotels", "Traditional guesthouses", "Business hotels"],
                    "price_range": "Low-Medium (AED 200-800/night)",
                    "best_for": ["Budget travelers", "Culture enthusiasts", "Business visitors"]
                },
                "business_bay": {
                    "vibe": "Modern business district with canal views and urban lifestyle",
                    "metro_access": "Red Line with Business Bay station",
                    "beach_distance": "15-20 minutes to beaches",
                    "key_attractions": ["Dubai Canal", "DIFC", "Gate Village", "Business Bay Bridge"],
                    "accommodation_types": ["Business hotels", "Serviced apartments", "Modern residences"],
                    "price_range": "Medium (AED 400-1200/night)",
                    "best_for": ["Business travelers", "Urban lifestyle seekers", "Canal views"]
                },
                "jumeirah": {
                    "vibe": "Upscale beachfront area with villas, culture, and family attractions",
                    "metro_access": "Limited - taxi or bus connections needed",
                    "beach_distance": "Beachfront location",
                    "key_attractions": ["Burj Al Arab", "Jumeirah Beach", "Madinat Jumeirah", "Wild Wadi"],
                    "accommodation_types": ["Beachfront resorts", "Luxury hotels", "Family resorts"],
                    "price_range": "High (AED 900-4000/night)",
                    "best_for": ["Families", "Beach lovers", "Luxury seekers"]
                },
                "jlt_marina": {
                    "vibe": "Residential towers with lakeside living and urban convenience",
                    "metro_access": "Red Line JLT station + Marina connections",
                    "beach_distance": "10-15 minutes to JBR Beach",
                    "key_attractions": ["JLT Lakes", "Dubai Marina proximity", "Cluster shopping"],
                    "accommodation_types": ["Serviced apartments", "Residential hotels", "Extended stays"],
                    "price_range": "Medium (AED 300-900/night)",
                    "best_for": ["Extended stays", "Business travelers", "Residential feel"]
                },
                "city_walk": {
                    "vibe": "Trendy outdoor shopping and dining with artistic urban design",
                    "metro_access": "Walking distance from Business Bay or taxi needed",
                    "beach_distance": "10-15 minutes to beaches",
                    "key_attractions": ["City Walk shopping", "Green Planet", "Hub Zero", "Art installations"],
                    "accommodation_types": ["Boutique hotels", "Urban residences", "Lifestyle apartments"],
                    "price_range": "Medium-High (AED 600-1500/night)",
                    "best_for": ["Trendy travelers", "Art enthusiasts", "Outdoor dining lovers"]
                }
            },
            "transport_guidance": {
                "metro_basics": {
                    "lines": {
                        "red_line": "Airport-Jebel Ali (covers Marina, Downtown, Business Bay)",
                        "green_line": "Creek-Airport (covers Deira, Bur Dubai, Healthcare City)",
                        "blue_line": "Under construction (will connect Al Qusais to Al Maktoum Airport)"
                    },
                    "operating_hours": {
                        "saturday_wednesday": "5:00 AM - 12:00 AM (midnight)",
                        "thursday": "5:00 AM - 1:00 AM",
                        "friday": "1:00 PM - 1:00 AM"
                    },
                    "nol_card_types": {
                        "silver_card": "Standard card (AED 25: AED 6 card + AED 19 credit)",
                        "gold_card": "Business/First class (AED 25: AED 6 card + AED 19 credit)",
                        "day_pass": "1-day unlimited rides (AED 22)",
                        "tourist_pass": "7-day unlimited (AED 80)"
                    },
                    "zones_and_costs": {
                        "zone_1": "AED 3 (short distances within zone)",
                        "zone_2": "AED 5 (cross one zone boundary)",
                        "zone_3": "AED 7.5 (longest distances crossing multiple zones)"
                    }
                },
                "tram_system": {
                    "route": "Dubai Marina to Al Sufouh (connects to Red Line)",
                    "stations": ["Marina", "JBR", "Media City", "American University", "Mall of Emirates"],
                    "cost": "AED 3 (included in Nol card system)",
                    "frequency": "Every 6-8 minutes during peak hours"
                },
                "bus_network": {
                    "coverage": "Extensive network covering all areas not served by metro",
                    "cost": "AED 2-7 depending on distance",
                    "features": ["Air conditioning", "WiFi on most buses", "Real-time tracking app"]
                },
                "taxi_ride_hail": {
                    "rta_taxis": {
                        "cost": "AED 5 flag fall + AED 1.96/km",
                        "availability": "24/7",
                        "features": ["Card payment accepted", "Wheelchair accessible options", "Ladies taxi (pink)"]
                    },
                    "ride_hail_apps": {
                        "uber": "International app with local operations",
                        "careem": "Regional leader, now owned by Uber",
                        "hala_taxi": "Official RTA app for booking taxis"
                    },
                    "cost_estimates": {
                        "airport_downtown": "AED 80-120",
                        "downtown_marina": "AED 40-60",
                        "marina_palm": "AED 25-40"
                    }
                },
                "airport_transfers": {
                    "metro": "Red Line direct from Terminals 1&3 (AED 7.5)",
                    "taxi": "AED 80-150 to city center + AED 25 airport surcharge",
                    "bus": "Route 102 to various destinations (AED 6)",
                    "private_transfer": "AED 200-400 depending on vehicle and destination"
                },
                "practicalities": {
                    "connectivity": {
                        "esim_providers": ["Airalo", "Nomad", "GigSky"],
                        "local_sim": "Etisalat, du, Virgin Mobile available at airport",
                        "wifi_availability": "Free in malls, hotels, cafes, metro stations",
                        "data_costs": "Tourist SIM: AED 55-100 for 7-30 days unlimited"
                    },
                    "power_adapters": {
                        "plug_type": "Type G (British 3-pin) - same as UK, Hong Kong, Singapore",
                        "voltage": "220-240V, 50Hz",
                        "availability": "Available in electronics stores and airports"
                    },
                    "tipping_culture": {
                        "restaurants": "10-15% (often included in bill as service charge)",
                        "taxis": "Round up to nearest AED 5-10",
                        "hotels": "AED 10-20 for housekeeping, AED 5-10 for bellhop",
                        "spas": "15-20% customary",
                        "tours": "AED 20-50 per person for guides"
                    },
                    "public_holidays": {
                        "fixed_dates": ["New Year (Jan 1)", "Commemoration Day (Nov 30)", "National Day (Dec 2-3)"],
                        "islamic_holidays": ["Eid Al Fitr (3 days)", "Eid Al Adha (3 days)", "Islamic New Year", "Prophet's Birthday"],
                        "note": "Islamic holidays follow lunar calendar and dates vary yearly"
                    },
                    "cultural_norms": {
                        "dress_code": {
                            "general": "Modest dress required - cover shoulders and knees in public",
                            "malls": "Smart casual, no beachwear or revealing clothing",
                            "mosques": "Full coverage required, headscarves for women (provided at entrance)",
                            "beaches": "Swimwear OK at beach clubs and hotel pools, cover up walking to/from",
                            "restaurants": "Smart casual to formal depending on venue"
                        },
                        "ramadan_guidelines": {
                            "eating_drinking": "Not in public during daylight hours (6 AM - 7 PM)",
                            "business_hours": "Reduced hours for many businesses and government offices",
                            "iftar": "Breaking fast meal - many hotels offer special buffets",
                            "music_events": "Limited live music and entertainment during holy month"
                        },
                        "friday_prayers": {
                            "timing": "12:00-14:00 approximately",
                            "impact": "Some businesses close, malls may have reduced hours",
                            "respect": "Lower volume near mosques, avoid loud activities"
                        },
                        "alcohol_rules": {
                            "licensed_venues": "Hotels, restaurants, bars with license only",
                            "age_limit": "21+ strictly enforced with ID required",
                            "public_consumption": "Strictly forbidden - heavy fines and legal action",
                            "purchase_license": "Residents need license, tourists can drink in licensed venues only"
                        }
                    }
                },
                "shopping_guide": {
                    "malls_vs_souks": {
                        "malls": {
                            "advantages": ["Fixed prices", "Air conditioning", "International brands", "Food courts", "Entertainment"],
                            "payment": "Cards accepted everywhere",
                            "best_for": "International shopping, families, comfort",
                            "hours": "10 AM - 10 PM (extended on weekends)"
                        },
                        "souks": {
                            "advantages": ["Authentic experience", "Bargaining opportunities", "Unique items", "Lower prices", "Cultural immersion"],
                            "payment": "Cash preferred, some accept cards",
                            "best_for": "Cultural experience, unique gifts, price-conscious shoppers",
                            "hours": "9 AM - 10 PM (closed Friday mornings)"
                        }
                    },
                    "bargaining_guide": {
                        "where_to_bargain": ["Gold Souk", "Spice Souk", "Textile Souk", "Perfume Souk", "Traditional markets"],
                        "where_fixed_price": ["Malls", "Department stores", "Chain shops", "Supermarkets"],
                        "bargaining_tips": [
                            "Start at 30-40% of asking price",
                            "Be prepared to walk away",
                            "Bundle multiple items for better deals",
                            "Cash payments get better prices",
                            "Remain polite and friendly"
                        ],
                        "common_phrases": {
                            "too_expensive": "Ghali kteer (Arabic) or This is too expensive",
                            "best_price": "What's your best price?",
                            "final_offer": "This is my final offer"
                        }
                    },
                    "vat_refund": {
                        "eligibility": "Tourists with visit visa, minimum AED 250 purchase per store",
                        "process": "Get tax refund form at store → Visit refund counter at airport → Present receipts and passport",
                        "refund_rate": "5% VAT minus processing fees (usually 3-4% net refund)",
                        "locations": "Available at Dubai airports, some malls have Planet Tax Free counters",
                        "time_limit": "Must claim within 90 days of purchase"
                    },
                    "what_to_buy": {
                        "gold_jewelry": "22K-24K gold, competitive prices, authentic certification required",
                        "perfumes_oud": "Traditional Arabic perfumes, oud (agarwood), international brands",
                        "spices": "Saffron, cardamom, cinnamon, traditional spice blends",
                        "dates": "Medjool dates, date products, Arabic sweets",
                        "carpets": "Persian, Afghan, and Arabic carpets - negotiate heavily",
                        "electronics": "Duty-free prices, latest models, warranty considerations",
                        "textiles": "Pashminas, scarves, traditional fabrics, tailoring services"
                    }
                },
                "dining_cultural_guide": {
                    "emirati_cuisine": {
                        "must_try_dishes": {
                            "machboos": "Traditional spiced rice with meat or fish - UAE's national dish",
                            "al_harees": "Wheat and meat porridge, especially during Ramadan",
                            "luqaimat": "Sweet dumplings with date syrup - popular dessert",
                            "khanfaroosh": "Traditional pastry similar to funnel cake",
                            "shawarma": "Middle Eastern wrap - Dubai street food staple",
                            "manakish": "Flatbread with zaatar, cheese, or meat"
                        },
                        "where_to_find": [
                            "Al Fanar Restaurant (multiple locations)",
                            "Arabian Tea House (Al Fahidi)",
                            "Logma (City Walk, DIFC)",
                            "Seven Sands (multiple locations)",
                            "Local House Restaurant (various malls)"
                        ]
                    },
                    "dietary_accommodations": {
                        "halal": "Standard in Dubai - 95% of restaurants serve halal food",
                        "vegetarian": "Excellent options - Indian, Lebanese, Mediterranean cuisines",
                        "vegan": "Growing scene - Life'n One, Wild & Moon, Comptoir 102",
                        "gluten_free": "Available at most international restaurants, ask for 'gluten-free menu'",
                        "kosher": "Limited options - mostly in hotels, advance booking recommended",
                        "allergies": "Restaurants well-equipped to handle common allergies with proper notice"
                    },
                    "dining_etiquette": {
                        "general_rules": [
                            "Use right hand for eating and greeting",
                            "Dress modestly even in restaurants",
                            "Remove shoes if dining on floor (traditional Arabic restaurants)",
                            "Sharing food is common and appreciated"
                        ],
                        "ramadan_considerations": [
                            "Many restaurants closed during day",
                            "Special iftar buffets available",
                            "Book iftar meals in advance",
                            "Respect fasting by eating discreetly in hotels"
                        ]
                    },
                    "reservation_culture": {
                        "required": "Fine dining restaurants, Friday brunch, special occasions",
                        "recommended": "Popular restaurants, weekend dinners, beachfront venues",
                        "walk_in_friendly": "Food courts, casual dining, street food venues",
                        "booking_platforms": ["OpenTable", "Zomato", "Entertainer app", "Direct restaurant booking"]
                    },
                    "global_cuisines": {
                        "indian": ["Tresind", "Bombay Borough", "Carnival by Tresind", "Saravana Bhavan"],
                        "asian": ["Nobu", "Zuma", "Hakkasan", "Buddha Bar", "Pai Thai"],
                        "european": ["La Petite Maison", "Ossiano", "Nathan Outlaw", "STAY by Yannick Alleno"],
                        "middle_eastern": ["Abdel Wahab", "Em Sherif", "Maison Mathis", "Al Nafoorah"],
                        "international_fusion": ["CÉ LA VIE", "Atmosphere", "Skybar", "40 Kong"]
                    }
                },
                "activities_events": {
                    "seasonal_events": {
                        "dubai_shopping_festival": {
                            "when": "January - February (6 weeks)",
                            "highlights": "Massive discounts, fireworks, concerts, cultural shows",
                            "special_offers": "Up to 75% off, buy-one-get-one deals, luxury prizes"
                        },
                        "dubai_food_festival": {
                            "when": "February - March (3 weeks)",
                            "highlights": "Restaurant specials, food trucks, celebrity chef events",
                            "special_offers": "Prix fixe menus, cooking classes, food tours"
                        },
                        "dubai_summer_surprises": {
                            "when": "June - August",
                            "highlights": "Indoor activities, mall promotions, family events",
                            "special_offers": "Hotel packages, attraction discounts, shopping deals"
                        },
                        "ramadan_events": {
                            "when": "Islamic month of Ramadan (dates vary)",
                            "highlights": "Iftar tents, cultural shows, traditional markets",
                            "considerations": "Adjusted business hours, respectful behavior required"
                        }
                    },
                    "year_round_attractions": {
                        "iconic_must_see": [
                            "Burj Khalifa observation decks (AED 149-500)",
                            "Dubai Fountain shows (Free, every 30 minutes)",
                            "Burj Al Arab exterior viewing (Free from Jumeirah Beach)",
                            "Palm Jumeirah monorail ride (AED 25 return)"
                        ],
                        "cultural_educational": [
                            "Museum of the Future (AED 145)",
                            "Dubai Museum in Al Fahidi Fort (AED 3)",
                            "Etihad Museum (AED 25)",
                            "Saruq Al-Hadid Archaeological Museum (AED 20)"
                        ],
                        "family_entertainment": [
                            "Dubai Aquarium & Underwater Zoo (AED 120)",
                            "IMG Worlds of Adventure (AED 300-345)",
                            "Wild Wadi Waterpark (AED 250-295)",
                            "Dubai Miracle Garden (AED 75, seasonal)"
                        ],
                        "adventure_sports": [
                            "Skydiving Dubai (AED 2200)",
                            "Desert safari with BBQ (AED 150-300)",
                            "Hot air balloon rides (AED 1200)",
                            "Jet skiing at Marina (AED 200-400/hour)"
                        ]
                    },
                    "water_activities": {
                        "beaches": [
                            "JBR Beach (Free, public facilities)",
                            "Jumeirah Beach (Free, less crowded)",
                            "La Mer (Free entry, paid activities)",
                            "Kite Beach (Free, water sports hub)"
                        ],
                        "waterparks": [
                            "Aquaventure at Atlantis (AED 315)",
                            "Wild Wadi (AED 295)",
                            "Laguna Waterpark at La Mer (AED 195)",
                            "Splash Pad at various locations (Free)"
                        ],
                        "marine_experiences": [
                            "Dubai Aquarium tunnel walk (AED 120)",
                            "Dolphin encounters at Atlantis (AED 950)",
                            "Snorkeling trips to Fujairah (AED 300-500)",
                            "Yacht charters from Marina (AED 3000-8000/day)"
                        ]
                    }
                }
            },
            "medical_tourism_2023": {
                "overview": "Dubai has rapidly grown into a leading medical tourism hub, attracting patients worldwide for high-quality healthcare and wellness treatments",
                "2023_statistics": {
                    "international_patients": "691,000 medical tourists (+2.5% from 674,000 in 2022)",
                    "direct_spending": "AED 1.03 billion ($280.4 million)",
                    "indirect_economic_impact": "AED 2.3 billion ($626 million) contributing to GDP",
                    "growth_trajectory": {
                        "2021": "630,000 medical tourists",
                        "2022": "674,000 medical tourists (AED 992M spending)",
                        "2023": "691,000 medical tourists (AED 1.03B spending)"
                    }
                },
                "patient_demographics": {
                    "gender_split": {
                        "women": "58% of medical tourists",
                        "men": "42% of medical tourists"
                    },
                    "geographic_distribution": {
                        "asia": "33% of visitors",
                        "gcc_countries": "28%",
                        "europe_cis": "23%",
                        "other_regions": "16%"
                    }
                },
                "top_specialties": {
                    "dentistry": "29% of demand - dental implants, cosmetic dentistry, orthodontics",
                    "dermatology": "27% of demand - laser treatments, cosmetic procedures, skin care",
                    "gynecology": "13% of demand - fertility treatments (IVF), women's health services",
                    "other_specialties": "Cosmetic surgery, orthopedics, cardiology, wellness retreats"
                },
                "key_facilities": {
                    "dubai_healthcare_city": "Dedicated medical tourism zone with dozens of clinics and hospitals",
                    "government_hospitals": "Rashid Hospital, Dubai Hospital, Latifa Hospital",
                    "private_hospitals": "American Hospital, Mediclinic, Saudi German Hospital, Aster",
                    "specialized_centers": "Orthopedic centers, fertility clinics, cosmetic surgery centers"
                },
                "advantages": {
                    "quality": "Western-trained doctors, international standards, English-speaking staff",
                    "cost": "Competitive pricing compared to Western markets",
                    "convenience": "Medical visa support, shorter wait times, advanced technology",
                    "location": "Strategic hub for regional patients, excellent connectivity"
                }
            },
            "business_events_mice_2025": {
                "overview": "Dubai is a leading global MICE (Meetings, Incentives, Conferences, Exhibitions) destination",
                "h1_2025_performance": {
                    "successful_bids": "249 events secured for 2025-2029",
                    "total_submissions": "391 bids submitted",
                    "conversion_rate": "64% (up from 58% in H1 2024)",
                    "expected_delegates": "127,087 delegates (35% YoY increase)",
                    "growth": "29% increase in bid submissions"
                },
                "major_events_pipeline": {
                    "2025_2026": {
                        "token2049": "15,000 delegates (2026) - returning cryptocurrency event",
                        "google_conferences": "4,000 delegates each (2026, 2028)",
                        "isuog_congress": "2,000 delegates (2026) - World Congress on Ultrasound",
                        "ctbuh_conference": "1,500 delegates (2026) - Council on Tall Buildings",
                        "isea_symposium": "1,000 delegates (2026) - Electronic Art Symposium"
                    },
                    "2027": {
                        "cervical_spine_congress": "800 delegates - medical congress",
                        "medical_informatics": "Major international medical event",
                        "isaps_olympiad": "Global medical congress"
                    },
                    "2028_2029": {
                        "sibos_2029": "12,000 delegates - major financial services event",
                        "space_research_assembly": "International space research conference (2028)",
                        "computer_vision_conference": "Tech conference (2029)"
                    }
                },
                "corporate_incentives": {
                    "africa_energy_forum": "2,000 delegates (2026)",
                    "herbalife_incentive": "2,400 delegates",
                    "planisware_incentive": "1,300 delegates",
                    "forever_living_rally": "Global corporate event (2026)"
                },
                "infrastructure": {
                    "dubai_world_trade_centre": "Regional MICE hub with world-class facilities",
                    "expo_city": "Legacy venue from Expo 2020 with massive capacity",
                    "coca_cola_arena": "Major events and entertainment venue",
                    "dubai_association_centre": "Supporting business events ecosystem"
                },
                "market_position": {
                    "global_ranking": "#1 globally for association meeting attendance",
                    "2024_performance": "437 successful bids (20% increase YoY)",
                    "regional_market": "$53.63B (2022) → $76.67B (2028) - 6.1% annual growth",
                    "strategic_alignment": "Supporting Dubai Economic Agenda D33"
                }
            },
            "accessibility_services": {
                "overview": "Dubai uses 'People of Determination' terminology and leads globally in accessibility for travelers with disabilities",
                "transportation": {
                    "specialized_taxis": {
                        "service": "24/7 People of Determination Taxi with wheelchair-accessible vehicles",
                        "booking": "DTC App, +971 4 208 0190, 80088088, Bolt platform",
                        "discount": "50% off with Sanad Tourist Card",
                        "features": "Wheelchair lifts, space for 2 wheelchairs, companion seating, trained drivers"
                    },
                    "public_transport": {
                        "metro": "Wheelchair spaces, tactile guidance, audio/visual alerts for all disabilities",
                        "buses": "Accommodates up to 2 wheelchairs, accessible design",
                        "water_transport": "Wheelchair ramps on ferries, assistance at marine stations",
                        "free_travel": "NOL card holders get free metro and bus travel"
                    }
                },
                "airport_services": {
                    "dxb_enhancements": "520+ hearing loops installed (world's largest airport deployment)",
                    "available_services": [
                        "Priority drop-off zones and dedicated check-in",
                        "Wheelchair services and immigration assistance",
                        "Complimentary parking for People of Determination",
                        "Visual/hearing impairment support",
                        "Autism and hidden disability assistance",
                        "Continuous supervision available"
                    ],
                    "emirates_innovations": {
                        "be_my_eyes_app": "First airline globally to offer this visual assistance service",
                        "vr_airport_tours": "Virtual reality tours for trip preparation",
                        "sign_language_robot": "Automated sign language assistance",
                        "sensory_guides": "For neurodivergent travelers at Terminal 3",
                        "wheelchair_protection": "Advanced wheelchair protection devices"
                    }
                },
                "sanad_tourist_card": {
                    "application": "Digital through Dubai Now app (24-hour processing)",
                    "requirements": "UAE PASS account + medical documentation",
                    "benefits": [
                        "Exclusive discounts at attractions, restaurants, retail",
                        "Seamless city-wide access",
                        "Available for tourists, residents, and citizens"
                    ]
                },
                "infrastructure": {
                    "hotels": "Roll-in showers, step-free access, spacious accommodations widely available",
                    "attractions": "Many provide specialized services and accessibility features",
                    "public_spaces": "Accessible parking, walkways, building entrances throughout city",
                    "legal_framework": "Law No. 3 of 2022 ensuring rights of People of Determination"
                },
                "contact_information": {
                    "pod_taxi": "+971 4 208 0190 / 80088088 (24/7 booking, 50% discount with Sanad)",
                    "mobility_services": "+971 4 898 0300 (equipment rentals, accessibility solutions)",
                    "dtc_customer_service": "8009090 (general taxi inquiries)",
                    "tourism_info": "Visit Dubai website for comprehensive accessibility guides"
                }
            },
            "michelin_fine_dining_2025": {
                "overview": "Dubai achieved culinary milestone in 2025 with first-ever three Michelin star restaurants",
                "three_star_restaurants": {
                    "tresind_studio": {
                        "location": "St. Regis Gardens, The Palm Jumeirah",
                        "chef": "Himanshu Saini",
                        "cuisine": "Modern Indian",
                        "historic_achievement": "First Indian restaurant in the world to earn three Michelin stars",
                        "world_ranking": "#11 on The World's 50 Best Restaurants 2024",
                        "dining_experience": "Immersive Indian concept, 60% vegetarian menu option, philosophy: 'Atithi Devo Bhava' (Guest Is God)",
                        "awards": "Winner of 'The Art of Hospitality' award at MENA's 50 Best Restaurants 2022"
                    },
                    "fzn_by_bjorn_frantzen": {
                        "location": "Atlantis The Palm, Crescent Road",
                        "chef": "Björn Frantzén (Head Chef: Torsten Vildgaard)",
                        "cuisine": "Modern European with Scandinavian and Asian influences",
                        "historic_achievement": "First restaurant in UAE to receive three Michelin stars",
                        "unique_record": "Makes Björn Frantzén the only chef worldwide with three separate three-star restaurants",
                        "dining_experience": "Intimate 27 seats, multi-stage dining from lounge to open kitchen",
                        "pricing": {
                            "tasting_menu": "AED 2,000",
                            "wine_pairings": "AED 1,400-5,000",
                            "non_alcoholic_pairing": "AED 750"
                        }
                    }
                },
                "michelin_overview_2025": {
                    "total_recognized": "119 restaurants covering 35+ cuisine types",
                    "star_distribution": {
                        "3_stars": "2 restaurants (Trèsind Studio, FZN by Björn Frantzén)",
                        "2_stars": "3 restaurants (Row on 45, Il Ristorante – Niko Romito, Stay by Yannick Alleno)",
                        "1_star": "14 restaurants (including new additions Manāo and Jamavar)",
                        "bib_gourmand": "22 restaurants",
                        "green_stars": "3 restaurants (Boca, Lowe, Teible)"
                    }
                },
                "emirati_cuisine": {
                    "must_try_dishes": {
                        "al_machboos": "Spiced rice with chicken/lamb/fish, similar to biryani with cardamom and dried limes (national dish)",
                        "harees": "Slow-cooked wheat and meat porridge, rich texture, popular during Ramadan",
                        "thareed": "Bread casserole with regag flatbread layered with meat/vegetable stew",
                        "balaleet": "Sweet vermicelli noodles with omelette for breakfast",
                        "chabab": "Cardamom pancakes",
                        "luqaimat": "Deep-fried dough balls with date syrup or honey, especially during Ramadan"
                    },
                    "recommended_restaurants": "Al Fanar, SMCCU cultural meals, Al Khayma Heritage Restaurant (Bib Gourmand)"
                },
                "dining_customs": {
                    "tipping": "10% customary if service not included",
                    "ramadan_considerations": "Eating/drinking in public restricted during daylight, curtained restaurants available for tourists",
                    "alcohol_service": "Only at licensed venues (hotels, bars, clubs), legal drinking age 21",
                    "weekend_brunch": "Famous Friday brunch tradition with lavish buffets and drinks at hotels"
                }
            }
        }

    def get_relevant_info(self, query, context=None):
        """Extract relevant information based on query and context"""
        query_lower = query.lower()
        relevant_sections = []
        
        # Map query keywords to knowledge sections
        keyword_mapping = {
            "food|dining|restaurant|eat|restaurants|indian food|pakistani food|biryani|al ibrahimi|biryani pot|gazebo|kamat|indian restaurant|pakistani restaurant|deira restaurant|curry|tandoor|nightlife|club|bar|soho garden|soho|ce la vie|cé la vie|skybar|zero gravity|white dubai|rooftop|lounge|party|dance": "dining",
            "shop|mall|buy|souk": "shopping", 
            "transport|metro|taxi|bus|drive": "transportation",
            "hospital|doctor|health|medical": "healthcare",
            "attraction|visit|tourist|sightseeing": "attractions",
            "visa|emirates id|license|government": "government_services",
            "area|neighborhood|location|where": "areas",
            "hotel|stay|accommodation|resort": "hotels",
            "safe|safety|security|women|crime|dangerous|solo|travel|tips|advice": "safety",
            "english|language|speak|understand|communicate|translation|barrier": "language",
            "club|clubs|bar|bars|nightlife|party|dance|music|entertainment|rooftop|lounge": "nightlife",
            "weather|climate|temperature|hot|cold|rain|summer|winter|clothes|clothing": "weather",
            "culture|custom|etiquette|tradition|religion|dress|modest|ramadan|friday": "culture",
            "budget|cost|money|price|cheap|expensive|dirham|aed|currency|exchange": "budget",
            "atm|atms|bank|banking|cash|withdraw|currency|usd|dollars|visa card|mastercard": "banking_services",
            "family|families|kids|children|child|playground|activities|stroller": "families",
            "plan|planning|itinerary|trip|visit|days|schedule|when|best time": "pre_trip_planning",
            "visa|passport|entry|requirements|immigration|documents": "pre_trip_planning",
            "cheap|budget|free|save|affordable|discount|deal": "budget_travel",
            "luxury|expensive|premium|exclusive|vip|high end|fine dining": "luxury_experiences",
            "emergency|help|police|hospital|lost|problem|urgent|crisis": "emergency_info",
            "neighborhood|area|stay|accommodation|hotel|where to stay": "neighborhoods",
            "metro|tram|bus|transport|nol|taxi|uber|careem|airport": "transport_guidance",
            "event|events|festival|festivals|concert|concerts|show|shows|calendar|entertainment|basketball|comedy|untold": "events_calendar_2025",
            "global village|season 30|cultural pavilions|cultures|country pavilions|exo planet|cyber city|stunt show": "global_village_season_30",
            "statistics|visitors|tourism data|ranking|growth|occupancy|hotels count|international visitors|most visited": "tourism_statistics_2025",
            "winter|coolest winter|outdoor activities|camping|hiking|cycling|seasonal|october|november|december|january": "worlds_coolest_winter_2025",
            "current price|2025 price|pricing|ticket price|admission|cost|burj khalifa price|museum future price|desert safari price": "attractions",
            "miracle garden|flower garden|flowers|butterfly garden|topiary|disney characters|seasonal garden|guinness world record": "attractions",
            "desert conservation|arabian oryx|wildlife|conservation reserve|nature reserve|al maha|eco tourism|desert wildlife": "attractions",
            "medical tourism|health tourism|healthcare|dental|dentistry|dermatology|gynecology|ivf|fertility|cosmetic surgery|medical facilities": "medical_tourism_2023",
            "business events|mice|meetings|conferences|exhibitions|conventions|corporate events|incentives|trade shows|business tourism": "business_events_mice_2025",
            "accessibility|disability|wheelchair|people of determination|special needs|accessible taxi|sanad card|hearing loops": "accessibility_services",
            "michelin|michelin star|fine dining|tresind studio|fzn|bjorn frantzen|three star": "michelin_fine_dining_2025",
            "emirati cuisine|traditional emirati|local dishes|emirati dishes|al machboos|luqaimat|thareed|balaleet|harees|traditional food|local food|emirati food": "michelin_fine_dining_2025"
        }
        
        # Find matching sections
        import re
        for pattern, section in keyword_mapping.items():
            if re.search(pattern, query_lower):
                if section in self.knowledge_base:
                    relevant_sections.append(self.knowledge_base[section])
        
        # Add location-specific context
        location_context = ""
        if context and context.get('user_location'):
            location = context['user_location'].lower()
            location_context = f"Location Context: User is interested in {context['user_location']} area. "
            
            # Add specific area information
            for area_key, area_info in self.knowledge_base.get("areas", {}).items():
                if area_key in location:
                    location_context += f"{area_info} "
                    break
        
        # Add practical information for tourists
        if any(pattern in query_lower for pattern in ['tip', 'advice', 'help', 'guide', 'information']):
            location_context += "Practical Tourist Information: Include helpful tips, costs, timings, and local advice. "
            
        # Add persona-specific context
        if any(pattern in query_lower for pattern in ['budget', 'cheap', 'affordable', 'save']):
            location_context += "Budget Travel Focus: Prioritize free attractions, cheap eats, money-saving tips. "
        elif any(pattern in query_lower for pattern in ['luxury', 'premium', 'exclusive', 'fine dining']):
            location_context += "Luxury Travel Focus: Include high-end options, premium experiences, VIP services. "
        elif any(pattern in query_lower for pattern in ['family', 'kids', 'children']):
            location_context += "Family Travel Focus: Include kid-friendly activities, family facilities, safety tips. "
        elif any(pattern in query_lower for pattern in ['emergency', 'help', 'lost', 'problem']):
            location_context += "Emergency Assistance: Provide immediate help, contact numbers, step-by-step guidance. "
        
        # Format the knowledge for the AI
        knowledge_text = location_context
        if relevant_sections:
            knowledge_text += "Relevant Dubai Information:\n"
            for i, section in enumerate(relevant_sections, 1):
                if isinstance(section, dict):
                    knowledge_text += f"Section {i}:\n"
                    for key, value in section.items():
                        if isinstance(value, list):
                            knowledge_text += f"- {key}: {', '.join(value)}\n"
                        else:
                            knowledge_text += f"- {key}: {value}\n"
                    knowledge_text += "\n"
        
        # Ensure we always have some basic information
        if not relevant_sections and not any(keyword in query_lower for keyword in ['hello', 'hi', 'thanks']):
            knowledge_text += "\nGeneral Dubai Information: Dubai is a modern city in the UAE, known for luxury shopping, ultramodern architecture, and vibrant nightlife. It's a major business hub and tourist destination.\n"
            
        return knowledge_text

    def get_area_recommendations(self, area_name):
        """Get specific recommendations for an area"""
        area_lower = area_name.lower()
        
        area_specific = {
            "downtown": {
                "dining": ["At.mosphere (Burj Khalifa)", "Zuma", "La Petite Maison"],
                "shopping": ["Dubai Mall", "Souk Al Bahar"],
                "attractions": ["Burj Khalifa", "Dubai Fountain", "Dubai Aquarium"]
            },
            "marina": {
                "dining": ["Pier 7", "Zero Gravity", "Barasti Beach Bar"],
                "shopping": ["Dubai Marina Mall", "Marina Walk"],
                "attractions": ["Dubai Marina Walk", "Marina Beach", "Skydiving Dubai"]
            },
            "jbr": {
                "dining": ["The Beach restaurants", "Ripe Market", "Beach bars"],
                "shopping": ["The Beach", "Marina Walk"],
                "attractions": ["JBR Beach", "Ain Dubai", "Water sports"]
            },
            "jumeirah": {
                "hotels": ["Jumeirah Beach Hotel", "Four Seasons Resort Dubai", "Le Meridien Mina Seyahi", "Sheraton Jumeirah Beach Resort", "Hilton Dubai Jumeirah Beach"],
                "family_hotels": ["Jumeirah Beach Hotel (excellent kids club)", "Le Meridien Mina Seyahi (family rooms)", "Sheraton Jumeirah Beach Resort (kids activities)"],
                "dining": ["Nathan Outlaw at Al Mahara", "La Parrilla", "Shimmers", "Azure Beach"],
                "attractions": ["Jumeirah Beach", "Wild Wadi Waterpark", "Souk Madinat Jumeirah", "Burj Al Arab viewpoint"],
                "beaches": ["Jumeirah Beach (public)", "Sunset Beach", "Kite Beach"]
            }
        }
        
        return area_specific.get(area_lower, {})

    def get_emergency_info(self):
        """Return emergency contact information"""
        return {
            "emergency": "999",
            "police": "999", 
            "fire": "997",
            "ambulance": "998",
            "tourist_helpline": "800 DUBAI (38224)",
            "dubai_municipality": "800 900"
        }
