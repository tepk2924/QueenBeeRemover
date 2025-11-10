import numpy as np
import os
from terrariaworld import TerrariaWorld
from enumeration import TileID, Channel

world = TerrariaWorld()
loading_path = input("여왕벌 에벌레 제거하고 싶은 파일 드래그 드롭 : ")
dir_name = os.path.dirname(loading_path)
base_name = os.path.basename(loading_path)
base, extension = os.path.splitext(base_name)
base += "_QueenBeeLarvaRemoved"
base_name = base + extension
world.load_world(file_path=loading_path)
world.title += "_QueenBeeLarvaRemoved"

world.tiles.enter_editmode()
queen_bee_mask = np.where(world.tiles.tileinfos[:, :, Channel.TILETYPE] == TileID.Larva)
queen_bee_mask_row = queen_bee_mask[0]
queen_bee_mask_col = queen_bee_mask[1]

for r, c in zip(queen_bee_mask_row, queen_bee_mask_col):
    world.tiles.tileinfos[r, c, Channel.TILETYPE] = -1
    world.tiles.tileinfos[r, c, Channel.U] = 0
    world.tiles.tileinfos[r, c, Channel.V] = 0

world.tiles.exit_editmode()
saving_path = os.path.join(dir_name, base_name)
world.save_world(save_file_path=saving_path)

