from enum import Enum

class BiomeFamily(Enum):
    VOID = -1
    ARID = 0
    GRASSLAND = 1
    WOODLAND = 2
    WETLAND = 3
    OCEAN = 4
    ARCTIC = 5
    MOUNTAIN = 6

class Biome:
    MAGIC_NUMBER = 10

    def __init__(self, id: int, name: str, tier: int, family: BiomeFamily):
        self.id: int = id
        self.name: str = name
        self.tier: int = tier
        self.family: BiomeFamily = family

class BiomeGraph:
    def __init__(self):
        self.biomes: dict[int, Biome] = {}
        self.transitions: dict[int, list[int]] = {}

    # Add biome to graph
    def add_biome(self, biome: Biome):
        self.biomes[biome.id] = biome
        if biome.id not in self.transitions:
            self.transitions[biome.id] = []

    # Add family of biomes with transitions
    def add_family(self, family: BiomeFamily, names: list[str]):
        for tier, name in enumerate(names, start=1):
            biome = Biome(id=family.value + (tier - 1) * Biome.MAGIC_NUMBER, name=name, tier=tier, family=family)
            self.add_biome(biome)
            if tier > 1:
                self.add_transition_dual_direction(biome.id - Biome.MAGIC_NUMBER, biome.id)
                self.add_transition_dual_direction(biome.id, biome.id - Biome.MAGIC_NUMBER)

    # Get biome by ID
    def get_biome_by_id(self, biome_id: int) -> Biome | None:
        return self.biomes.get(biome_id)
    
    # Get biome by name
    def get_biome_by_name(self, name: str) -> Biome | None:
        for biome in self.biomes.values():
            if biome.name == name:
                return biome
        return None

    # Get biomes by family
    def get_family(self, family: BiomeFamily) -> list[Biome]:
        return [biome for biome in self.biomes.values() if biome.family == family]

    # Get biomes by tier
    def get_tier(self, tier: int) -> list[Biome]:
        return [biome for biome in self.biomes.values() if biome.tier == tier]

    # Add transition between biomes
    def add_transition_dual_direction(self, from_biome_id: int, to_biome_id: int):
        if from_biome_id not in self.transitions:
            self.transitions[from_biome_id] = []
        self.transitions[from_biome_id].append(to_biome_id)

        if to_biome_id not in self.transitions:
            self.transitions[to_biome_id] = []
        self.transitions[to_biome_id].append(from_biome_id)

    # Promote biome to next tier within same family
    def get_promotion(self, biome_id: int) -> Biome | None:
        biome = self.biomes.get(biome_id)
        if biome is None:
            raise ValueError(f"Biome ID {biome_id} not found in biome graph.")

        if biome.tier >= 3:
            return None

        neighbor_ids = self.transitions.get(biome_id, [])

        for neighbor_id in neighbor_ids:
            neighbor = self.biomes.get(neighbor_id)
            if neighbor and neighbor.tier == biome.tier + 1 and neighbor.family == biome.family:
                return neighbor

        return None

    # Demote biome to previous tier within same family
    def get_demotion(self, biome_id: int) -> Biome | None:
        biome = self.biomes.get(biome_id)
        if biome is None:
            raise ValueError(f"Biome ID {biome_id} not found in biome graph.")

        if biome.tier <= 1:
            return None

        neighbor_ids = self.transitions.get(biome_id, [])

        for neighbor_id in neighbor_ids:
            neighbor = self.biomes.get(neighbor_id)
            if neighbor and neighbor.tier == biome.tier - 1 and neighbor.family == biome.family:
                return neighbor

        return None

    # Get adjacent biomes of same tier but different family
    def get_adjacent_biomes(self, biome_id: int) -> list[Biome]:
        biome = self.biomes.get(biome_id)
        if biome is None:
            raise ValueError(f"Biome ID {biome_id} not found in biome graph.")
        
        if biome.tier >= 3:
            return []

        neighbor_ids = self.transitions.get(biome_id, [])
        neighbors = []
        for neighbor_id in neighbor_ids:
            neighbor = self.biomes.get(neighbor_id)
            if neighbor and neighbor.tier == biome.tier and neighbor.family != biome.family:
                neighbors.append(neighbor)
        return neighbors

    # Get all biomes
    def get_all_biomes(self) -> list[Biome]:
        return list(self.biomes.values())

    # Display biome graph
    def display(self):
        for biome_id, biome in self.biomes.items():
            neighbor_ids = self.transitions.get(biome_id, [])
            neighbor_names = [self.biomes[n_id].name for n_id in neighbor_ids if n_id in self.biomes]
            promotion = self.get_promotion(biome_id)
            demotion = self.get_demotion(biome_id)
            adjacents = self.get_adjacent_biomes(biome_id)
            adjacent_names = [adj.name for adj in adjacents]

            print(f"Biome ID: {biome_id}, Name: {biome.name}, Tier: {biome.tier}, Family: {biome.family.name}")
            print(f"  Promotion: {promotion.name if promotion else 'None'}")
            print(f"  Demotion: {demotion.name if demotion else 'None'}")
            print(f"  Adjacent: {', '.join(adjacent_names) if adjacent_names else 'None'}")

# Example usage
BIOMES = BiomeGraph()

# Add Void biome
BIOMES.add_biome(Biome(id=-1, name="Void", tier=0, family=BiomeFamily.VOID))

# Add families
BIOMES.add_family(BiomeFamily.ARID, ["Savanna", "Desert", "Lava Flats"])
BIOMES.add_family(BiomeFamily.GRASSLAND, ["Meadows", "Dense Grasslands", "Barren Fields"])
BIOMES.add_family(BiomeFamily.WOODLAND, ["Forest", "Jungle", "Ancient Jungle"])
BIOMES.add_family(BiomeFamily.WETLAND, ["Marsh", "Swamp", "Forsaken Mire"])
BIOMES.add_family(BiomeFamily.OCEAN, ["Coasts", "Ocean", "Abyssal Depths"])
BIOMES.add_family(BiomeFamily.ARCTIC, ["Tundra", "Boreal", "Frozen Wastes"])
BIOMES.add_family(BiomeFamily.MOUNTAIN, ["Foothills", "Mountains", "Skyward Peaks"])

# Connect biomes across families for adjacency
BIOMES.add_transition_dual_direction(BiomeFamily.ARID.value, BiomeFamily.GRASSLAND.value)
BIOMES.add_transition_dual_direction(BiomeFamily.GRASSLAND.value, BiomeFamily.WOODLAND.value)
BIOMES.add_transition_dual_direction(BiomeFamily.WOODLAND.value, BiomeFamily.WETLAND.value)
BIOMES.add_transition_dual_direction(BiomeFamily.WETLAND.value, BiomeFamily.OCEAN.value)
BIOMES.add_transition_dual_direction(BiomeFamily.OCEAN.value, BiomeFamily.ARCTIC.value)
BIOMES.add_transition_dual_direction(BiomeFamily.ARCTIC.value, BiomeFamily.MOUNTAIN.value)
BIOMES.add_transition_dual_direction(BiomeFamily.MOUNTAIN.value, BiomeFamily.ARID.value)
