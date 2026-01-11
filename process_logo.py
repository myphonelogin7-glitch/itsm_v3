from PIL import Image
import sys

def make_transparent(input_path, output_path):
    img = Image.open(input_path)
    img = img.convert("RGBA")
    datas = img.getdata()
    
    # Auto-detect background color from top-left pixel
    bg_color = datas[0]
    is_white_bg = bg_color[0] > 200 and bg_color[1] > 200 and bg_color[2] > 200
    
    new_data = []
    for item in datas:
        # Check transparency condition based on detected bg
        if is_white_bg:
            # Remove White-ish pixels
            if item[0] > 200 and item[1] > 200 and item[2] > 200:
                new_data.append((255, 255, 255, 0))
            else:
                new_data.append(item)
        else:
             # Remove Black-ish pixels (default behavior)
            if item[0] < 50 and item[1] < 50 and item[2] < 50:
                new_data.append((255, 255, 255, 0))
            else:
                new_data.append(item)

    img.putdata(new_data)
    img.save(output_path, "PNG")
    print(f"Saved transparent image to {output_path} (Detected {'White' if is_white_bg else 'Black'} Background)")

if __name__ == "__main__":
    if len(sys.argv) > 2:
        make_transparent(sys.argv[1], sys.argv[2])
    else:
        # Default behavior for logo if no args
        make_transparent("tcs_logo_white.png", "tcs_logo_transparent.png")
