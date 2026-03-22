def destroy_walls(wall_health):
    standing_walls = []
    for w in wall_health:
        if w > 0:
            standing_walls.append(w)
    return standing_walls
