import random
from biomes import BIOMES, BiomeFamily, Biome

class Point:
    def __init__(self, xy: tuple[int, int], value: float, biome: Biome = BIOMES.get_family(BiomeFamily.VOID)[0]):
        self.x: int = xy[0]
        self.y: int = xy[1]
        self.value: float = value
        self.biome: Biome = biome

class Map:
    def __init__(self, width: int, height: int):
        self.width: int = width
        self.height: int = height
        self.grid: list[list[Point]] = [
            [Point((x, y), random.uniform(1, 10), random.choice(BIOMES.get_all_biomes())) for x in range(width)]
            for y in range(height)
        ]

    def get_point(self, xy: tuple[int, int]) -> Point | None:
        if 0 <= xy[0] < self.width and 0 <= xy[1] < self.height:
            return self.grid[xy[1]][xy[0]]
        return None

    def generate_layout(self, noise_scale: float = 1.0, hole_scale: float = 0.5, hole_falloff: float = 2.0, smoothing_iterations: int = 3, warp: float = 5, warp_scale: float = 0.1, seed: int | None = None):
        # Set random seed for reproducibility
        if seed is not None:
            random.seed(seed)
            
        # Step 1: Generate base noise map
        if noise_scale <= 0:
            noise_scale = 1.0
        noise_width = max(1, int(self.width / noise_scale))
        noise_height = max(1, int(self.height / noise_scale))
        noise_map = [[random.triangular(1, 3, 1) for x in range(noise_width)] for y in range(noise_height)]

        # Step 2: Upscale noise map to match map size
        self.map = []
        for y in range(self.height):
            row = []
            ny = int(y / self.height * noise_height)
            for x in range(self.width):
                nx = int(x / self.width * noise_width)
                tier = noise_map[ny][nx]
                row.append(Point((x, y), tier))
            self.map.append(row)

        # Step 3: Subtract hole from center of noise map
        center_x = self.width / 2
        center_y = self.height / 2
        max_distance = ((center_x)**2 + (center_y)**2) ** 0.5
        for y in range(self.height):
            for x in range(self.width):
                point = self.map[y][x]
                distance = ((x - center_x)**2 + (y - center_y)**2) ** 0.5
                hole_value = hole_scale * (1 - (distance / max_distance) ** hole_falloff)
                point.value -= hole_value
                if point.value < 1:
                    point.value = 1

        # Step 4: Apply coherent warp (domain warping)
        if warp > 0 and warp_scale > 0:
            warp_noise_w = max(1, int(self.width * warp_scale))
            warp_noise_h = max(1, int(self.height * warp_scale))

            warp_x_noise = [
                [random.uniform(-1, 1) for _ in range(warp_noise_w)]
                for _ in range(warp_noise_h)
            ]
            warp_y_noise = [
                [random.uniform(-1, 1) for _ in range(warp_noise_w)]
                for _ in range(warp_noise_h)
            ]

            warped_values = [[0.0 for _ in range(self.width)] for _ in range(self.height)]

            for y in range(self.height):
                ny = int(y / self.height * warp_noise_h)
                for x in range(self.width):
                    nx = int(x / self.width * warp_noise_w)

                    dx = warp_x_noise[ny][nx] * warp
                    dy = warp_y_noise[ny][nx] * warp

                    src_x = min(max(int(x + dx), 0), self.width - 1)
                    src_y = min(max(int(y + dy), 0), self.height - 1)

                    warped_values[y][x] = self.map[src_y][src_x].value

            for y in range(self.height):
                for x in range(self.width):
                    self.map[y][x].value = warped_values[y][x]


        # Step 5: Smooth the map
        for _ in range(smoothing_iterations):
            new_map = [[point.value for point in row] for row in self.map]
            for y in range(self.height):
                for x in range(self.width):
                    neighbors = [
                        new_map[y + dy][x + dx]
                        for dy in (-1, 0, 1)
                        for dx in (-1, 0, 1)
                        if 0 <= y + dy < self.height and 0 <= x + dx < self.width
                    ]
                    self.map[y][x].value = sum(neighbors) / len(neighbors)
        
        # Step 6: Nomralize values to min(0) - max(1)
        min_value = min(point.value for row in self.map for point in row)
        max_value = max(point.value for row in self.map for point in row)
        denom = max_value - min_value or 1.0
        for y in range(self.height):
            for x in range(self.width):
                point = self.map[y][x]
                point.value = (point.value - min_value) / denom

    def paint_biomes(self):
        for y in range(self.height):
            for x in range(self.width):
                point = self.map[y][x]
                if point.value < 0.2:
                    point.biome = BIOMES.get_family(BiomeFamily.OCEAN)[0]
                elif point.value < 0.4:
                    point.biome = BIOMES.get_family(BiomeFamily.WETLAND)[0]
                elif point.value < 0.6:
                    point.biome = BIOMES.get_family(BiomeFamily.GRASSLAND)[0]
                elif point.value < 0.8:
                    point.biome = BIOMES.get_family(BiomeFamily.WOODLAND)[0]
                else:
                    point.biome = BIOMES.get_family(BiomeFamily.MOUNTAIN)[0]


