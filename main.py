from pixel_map import Map
from vis import run_visualization


def main():
    width = 400
    height = 200


    world_map = Map(width, height)
    world_map.generate_layout(
        noise_scale=15,
        hole_scale=2,
        hole_falloff=0.4,
        smoothing_iterations=50,
        warp=5,
        warp_scale=5,
    )
    world_map.paint_biomes()

    run_visualization(world_map)


if __name__ == "__main__":
    main()
