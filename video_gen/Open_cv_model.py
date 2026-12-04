import json

import cv2
import numpy as np

from cv_config import *


def side(x):
    return -1 if x < line_x else 1


crossings = []


def move_ball(ball_name, frame, frame_idx):
    ball = Balls[ball_name]

    # -- X
    if (
        Balls[f"{ball_name}"]["x"]
        >= (Params["width"] - Balls[f"{ball_name}"]["radius"])
        or Balls[f"{ball_name}"]["x"] <= Balls[f"{ball_name}"]["radius"]
    ):
        Balls[f"{ball_name}"]["x_speed"] *= -1

    # -- Y
    if (
        Balls[f"{ball_name}"]["y"]
        >= (Params["height"] - Balls[f"{ball_name}"]["radius"])
        or Balls[f"{ball_name}"]["y"] <= Balls[f"{ball_name}"]["radius"]
    ):
        Balls[f"{ball_name}"]["y_speed"] *= -1

    old_side = side(ball["x"])

    Balls[f"{ball_name}"]["x"] += Balls[f"{ball_name}"]["x_speed"]
    Balls[f"{ball_name}"]["y"] += Balls[f"{ball_name}"]["y_speed"]

    new_side = side(ball["x"])

    cv2.circle(frame, (ball["x"], ball["y"]), ball["radius"], ball["color"], -1)


out_video = cv2.VideoWriter("test.mp4", codec, fps, (Params["width"], Params["height"]))
for frame_idx in range(total_frames):
    frame = np.full(
        (Params["height"], Params["width"], 3), (40, 40, 40), dtype=np.uint8
    )
    cv2.line(frame, (line_x, 0), (line_x, Params["height"]), (255, 255, 255), 1)
    for ball_name in Balls:
        move_ball(ball_name, frame, frame_idx)
    out_video.write(frame)
out_video.release()
