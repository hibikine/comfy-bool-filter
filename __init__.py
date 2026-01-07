from .bool_filter import BoolFilterClass

NODE_CLASS_MAPPINGS = {
    "KageBoolFilter": BoolFilterClass
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "KageBoolFilter": "Bool Filter (Kage)"
}

__all__ = ['NODE_CLASS_MAPPINGS', 'NODE_DISPLAY_NAME_MAPPINGS']