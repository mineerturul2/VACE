# -*- coding: utf-8 -*-
# Copyright (c) Alibaba, Inc. and its affiliates.

class PlainImageAnnotator:
    def __init__(self, cfg):
        pass
    def forward(self, image):
        return image

class PlainVideoAnnotator:
    def __init__(self, cfg):
        pass
    def forward(self, frames):
        return frames

class PlainMaskAnnotator:
    def __init__(self, cfg):
        pass
    def forward(self, mask):
        return mask

class PlainMaskAugInvertAnnotator:
    def __init__(self, cfg):
        pass
    def forward(self, mask):
        return 255 - mask

class PlainMaskAugAnnotator:
    def __init__(self, cfg):
        pass
    def forward(self, mask):
        return mask

class PlainMaskVideoAnnotator:
    def __init__(self, cfg):
        pass
    def forward(self, mask):
        return mask

class PlainMaskAugVideoAnnotator:
    def __init__(self, cfg):
        pass
    def forward(self, masks):
        return masks

class PlainMaskAugInvertVideoAnnotator:
    def __init__(self, cfg):
        pass
    def forward(self, masks):
        return [255 - mask for mask in masks]

class ExpandMaskVideoAnnotator:
    def __init__(self, cfg):
        pass
    def forward(self, mask, expand_num):
        return [mask] * expand_num

class PlainPromptAnnotator:
    def __init__(self, cfg):
        pass
    def forward(self, prompt):
        return prompt


class FrameSelectAnnotator:
    """Extract a single frame by index from a sequence of video frames."""
    def __init__(self, cfg):
        self.frame_index = cfg.get('FRAME_INDEX', 0)

    def forward(self, frames, frame_index=None):
        if frame_index is None:
            frame_index = self.frame_index
        if frame_index < 0:
            frame_index = max(0, len(frames) + frame_index)
        frame_index = min(frame_index, len(frames) - 1)
        return frames[frame_index]