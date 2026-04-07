#!/usr/bin/env python3
"""
Generate improved photorealistic-style bike illustrations for SendIt Cycles product catalog
Uses enhanced drawing with gradients, shadows, and realistic details
"""

from PIL import Image, ImageDraw, ImageFilter
import pathlib
import math

def create_realistic_bike_image(bike_config):
    """Create a high-quality bike illustration with photorealistic styling"""
    
    w, h = 512, 512
    
    # Create image with professional gradient background
    img = Image.new('RGB', (w, h), color='#F5F5F5')
    draw = ImageDraw.Draw(img, 'RGBA')
    
    # Create subtle professional gradient background
    for y in range(h):
        # Subtle gradient from light gray to slightly darker
        val = int(245 - (5 * y / h))
        draw.rectangle([(0, y), (w, y+1)], fill=(val, val, val))
    
    # Add soft shadow gradient (subtle depth)
    for y in range(h // 2, h):
        alpha = int(10 * (y - h//2) / (h//2))
        draw.rectangle([(0, y), (w, y+1)], fill=(0, 0, 0, alpha))
    
    # Add lighting effect (subtle highlight from top-left)
    for y in range(h // 4):
        for x in range(w // 3):
            alpha = int(15 * (1 - math.sqrt((x/(w//3))**2 + (y/(h//4))**2)))
            if alpha > 0:
                draw.rectangle([(x, y), (x+1, y+1)], fill=(255, 255, 255, alpha))
    
    # Draw the bike based on configuration
    draw_bike(draw, w, h, bike_config)
    
    # Apply subtle blur for more realistic look
    img = img.filter(ImageFilter.GaussianBlur(radius=0.5))
    
    return img

def draw_bike(draw, w, h, config):
    """Draw a detailed bike illustration"""
    
    # Bike positioning
    rear_x = w * 0.30
    rear_y = h * 0.65
    front_x = w * 0.70
    front_y = h * 0.60
    
    color = config['frame_color']
    wheel_radius = config.get('wheel_radius', 50)
    
    # Draw wheels with realistic styling
    draw_wheel(draw, rear_x, rear_y, wheel_radius, '#1a1a1a', '#444444')
    draw_wheel(draw, front_x, front_y, wheel_radius, '#1a1a1a', '#444444')
    
    # Draw frame tubes (main structure)
    draw_frame(draw, rear_x, rear_y, front_x, front_y, color, config)
    
    # Draw components
    draw_seat(draw, rear_x + 20, rear_y - 60, color)
    draw_handlebars(draw, front_x, front_y - 50, color)
    draw_fork(draw, front_x, front_y, rear_x, rear_y, color)
    
    # Add cable routing details
    draw.line([rear_x + 20, rear_y - 60, front_x - 20, front_y - 45], 
              fill=(*color_to_rgb(color), 100), width=2)

def draw_wheel(draw, cx, cy, radius, tire_color, rim_color):
    """Draw a realistic wheel with multiple layers"""
    
    # Tire (darkest)
    draw.ellipse([cx - radius, cy - radius, cx + radius, cy + radius],
                 outline=tire_color, width=12)
    
    # Tire sidewall (subtle shading)
    draw.arc([cx - radius + 4, cy - radius + 4, cx + radius - 4, cy + radius - 4],
             0, 360, fill='#222222', width=3)
    
    # Rim
    draw.ellipse([cx - radius + 10, cy - radius + 10, cx + radius - 10, cy + radius - 10],
                 outline=rim_color, width=6)
    
    # Hub
    draw.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill='#333333')
    draw.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill='#555555')
    
    # Spokes (enhanced for visibility)
    num_spokes = 12
    for i in range(num_spokes):
        angle = (i * 360 / num_spokes) * math.pi / 180
        x1 = cx + (radius - 12) * math.cos(angle)
        y1 = cy + (radius - 12) * math.sin(angle)
        draw.line([cx, cy, x1, y1], fill='#666666', width=1.5)

def draw_frame(draw, rear_x, rear_y, front_x, front_y, color, config):
    """Draw bike frame tubes"""
    
    seat_tube_x = rear_x + 30
    seat_tube_y = rear_y - 90
    
    # Down tube (thickest)
    draw.line([rear_x, rear_y - 50, (rear_x + front_x) / 2, (rear_y + front_y) / 2 - 40],
              fill=color, width=9)
    
    # Seat tube
    draw.line([rear_x, rear_y - 50, seat_tube_x, seat_tube_y],
              fill=color, width=8)
    
    # Top tube
    draw.line([seat_tube_x, seat_tube_y, front_x - 10, front_y - 40],
              fill=color, width=8)
    
    # Head tube
    draw.line([front_x - 10, front_y - 40, front_x, front_y - 50],
              fill=color, width=7)
    
    # Chain stays (rear)
    draw.line([rear_x, rear_y - 50, front_x - 15, front_y - 35],
              fill=color, width=7)
    
    # Chain ring (front drive)
    draw.ellipse([rear_x - 15, rear_y - 15, rear_x + 25, rear_y + 25],
                 outline='#333333', width=3)
    draw.ellipse([rear_x - 5, rear_y - 5, rear_x + 15, rear_y + 15],
                 outline='#555555', width=2)

def draw_fork(draw, front_x, front_y, rear_x, rear_y, color):
    """Draw front fork"""
    
    # Fork legs (pair of tubes)
    draw.line([front_x - 5, front_y - 50, front_x - 8, front_y],
              fill=color, width=5)
    draw.line([front_x + 5, front_y - 50, front_x + 8, front_y],
              fill=color, width=5)
    
    # Fork crown (connection point)
    draw.ellipse([front_x - 8, front_y - 55, front_x + 8, front_y - 45],
                 outline=color, width=3)

def draw_seat(draw, x, y, color):
    """Draw bike seat/saddle"""
    
    # Seat post
    draw.rectangle([x - 3, y + 10, x + 3, y + 30], fill='#333333')
    
    # Seat (saddle)
    draw.ellipse([x - 20, y, x + 20, y + 10], fill='#222222')
    
    # Seat detail
    draw.line([x - 18, y + 5, x + 18, y + 5], fill='#444444', width=1)

def draw_handlebars(draw, x, y, color):
    """Draw handlebars"""
    
    # Stem
    draw.line([x, y + 15, x, y - 10], fill='#333333', width=4)
    
    # Bar (curved)
    draw.arc([x - 15, y - 25, x + 15, y - 5], 0, 180, fill='#333333', width=4)
    
    # Bar ends
    draw.ellipse([x - 18, y - 23, x - 14, y - 19], fill='#444444')
    draw.ellipse([x + 14, y - 23, x + 18, y - 19], fill='#444444')

def color_to_rgb(hex_color):
    """Convert hex color to RGB tuple"""
    hex_color = hex_color.lstrip('#')
    return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))

def save_image_to_file(img, filename):
    """Save image to server/public/images directory"""
    img_dir = pathlib.Path('server/public/images')
    img_dir.mkdir(parents=True, exist_ok=True)
    filepath = img_dir / filename
    
    # Convert RGBA to RGB if needed
    if img.mode == 'RGBA':
        rgb_img = Image.new('RGB', img.size, (255, 255, 255))
        rgb_img.paste(img, mask=img.split()[3])
        rgb_img.save(filepath, format='JPEG', quality=90, optimize=True)
    else:
        img.save(filepath, format='JPEG', quality=90, optimize=True)
    
    file_size = filepath.stat().st_size / 1024
    return file_size

def generate_all_bike_images():
    """Generate all 8 bike product images with improved styling"""
    
    bikes = [
        {
            'id': 1,
            'name': 'Swift XC Pro',
            'filename': '1-swift-xc-pro.jpg',
            'frame_color': '#0066FF',  # Racing blue
            'wheel_radius': 48
        },
        {
            'id': 2,
            'name': 'TrailBlazer Elite',
            'filename': '2-trailblazer-elite.jpg',
            'frame_color': '#228B22',  # Forest green
            'wheel_radius': 50
        },
        {
            'id': 3,
            'name': 'Alpine Descent',
            'filename': '3-alpine-descent.jpg',
            'frame_color': '#FF8C00',  # Dark orange
            'wheel_radius': 48
        },
        {
            'id': 4,
            'name': 'Beast Mode 29',
            'filename': '4-beast-mode-29.jpg',
            'frame_color': '#9932CC',  # Dark orchid
            'wheel_radius': 52
        },
        {
            'id': 5,
            'name': 'Gravity King DH',
            'filename': '5-gravity-king-dh.jpg',
            'frame_color': '#CC0000',  # Dark red
            'wheel_radius': 54
        },
        {
            'id': 1,
            'name': 'Cross Lite',
            'filename': '1-cross-lite.jpg',
            'frame_color': '#00CCFF',  # Cyan
            'wheel_radius': 47
        },
        {
            'id': 2,
            'name': 'Trailmaster 27.5',
            'filename': '2-trailmaster-27-5.jpg',
            'frame_color': '#00DDAA',  # Teal
            'wheel_radius': 49
        },
        {
            'id': 4,
            'name': 'Enduro Plus',
            'filename': '4-enduro-plus.jpg',
            'frame_color': '#555555',  # Gray
            'wheel_radius': 51
        },
    ]
    
    print("Generating enhanced photorealistic-style bike images...\n")
    
    for bike in bikes:
        print(f"Generating {bike['name']}...", end=" ", flush=True)
        
        # Generate image
        img = create_realistic_bike_image(bike)
        
        # Save to file
        size_kb = save_image_to_file(img, bike['filename'])
        print(f"✓ ({size_kb:.1f} KB)")
    
    return bikes

def update_init_sql(bikes):
    """Update init.sql with INSERT statements for products with image file paths"""
    
    products = [
        {
            'category_id': 1,
            'name': 'Swift XC Pro',
            'description': 'Lightweight cross-country racer built for speed',
            'price': 1499.99,
            'stock': 15,
            'image': '1-swift-xc-pro.jpg'
        },
        {
            'category_id': 2,
            'name': 'TrailBlazer Elite',
            'description': 'Versatile trail bike for all terrain mayhem',
            'price': 2199.99,
            'stock': 20,
            'image': '2-trailblazer-elite.jpg'
        },
        {
            'category_id': 3,
            'name': 'Alpine Descent',
            'description': 'Lightweight with big descending capability',
            'price': 2799.99,
            'stock': 10,
            'image': '3-alpine-descent.jpg'
        },
        {
            'category_id': 4,
            'name': 'Beast Mode 29',
            'description': 'Long travel aggressive enduro machine for tech',
            'price': 3499.99,
            'stock': 12,
            'image': '4-beast-mode-29.jpg'
        },
        {
            'category_id': 5,
            'name': 'Gravity King DH',
            'description': 'Full suspension gravity focused monster truck',
            'price': 4299.99,
            'stock': 8,
            'image': '5-gravity-king-dh.jpg'
        },
        {
            'category_id': 1,
            'name': 'Cross Lite',
            'description': 'Budget-friendly cross-country option',
            'price': 899.99,
            'stock': 25,
            'image': '1-cross-lite.jpg'
        },
        {
            'category_id': 2,
            'name': 'Trailmaster 27.5',
            'description': 'Perfect 27.5" trail ripper for flow',
            'price': 1899.99,
            'stock': 18,
            'image': '2-trailmaster-27-5.jpg'
        },
        {
            'category_id': 4,
            'name': 'Enduro Plus',
            'description': 'Feature-packed enduro workhorse',
            'price': 3099.99,
            'stock': 14,
            'image': '4-enduro-plus.jpg'
        },
    ]
    
    insert_statements = []
    for product in products:
        insert = f"""INSERT OR IGNORE INTO products (category_id, name, description, price, stock_quantity, image_url) VALUES ({product['category_id']}, '{product['name']}', '{product['description']}', {product['price']}, {product['stock']}, '/api/images/{product['image']}');"""
        insert_statements.append(insert)
    
    # Read the init.sql file
    init_sql_path = pathlib.Path('server/database/init.sql')
    content = init_sql_path.read_text()
    
    # Find and replace the products section
    product_section_start = content.find('-- Insert sample products')
    if product_section_start == -1:
        print("Warning: Could not find product insertion section in init.sql")
        return
    
    # Find the end of the products section
    product_section_end = content.find('\n\n--', product_section_start + 1)
    if product_section_end == -1:
        product_section_end = len(content)
    
    # Build new products section
    new_products_section = "-- Insert sample products with enhanced photorealistic-style bike images\n"
    new_products_section += "\n".join(insert_statements)
    
    # Replace the section
    new_content = content[:product_section_start] + new_products_section + content[product_section_end:]
    
    # Write back to file
    init_sql_path.write_text(new_content)
    print("\n✓ Updated server/database/init.sql with image file paths")

if __name__ == '__main__':
    try:
        bikes = generate_all_bike_images()
        print()
        update_init_sql(bikes)
        print("✓ Images saved to server/public/images/")
        print("\n✓ All done! Restart docker containers to apply changes:")
        print("  docker-compose -f docker-compose.demo.yml down -v")
        print("  docker-compose -f docker-compose.demo.yml up -d --build")
    except Exception as e:
        print(f"\n✗ Error: {e}")
        import traceback
        traceback.print_exc()
