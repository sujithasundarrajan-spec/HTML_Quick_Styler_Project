class ColorPaletteGenerator:

    palettes = {
        "modern": ["#6366F1","#8B5CF6","#EC4899"],
        "ocean": ["#0EA5E9","#0284C7","#0369A1"],
        "forest": ["#16A34A","#15803D","#166534"],
        "sunset": ["#F97316","#EA580C","#DC2626"],
        "luxury": ["#111827","#D4AF37","#1F2937"],
        "creative": ["#F43F5E","#8B5CF6","#06B6D4"],
        "minimal": ["#111111","#777777","#DDDDDD"],
        "vibrant": ["#22C55E","#E11D48","#F59E0B"]
    }

    def get_palette(self, style):
        return self.palettes.get(style, self.palettes["modern"])