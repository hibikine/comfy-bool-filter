class AnyType(str):
    def __ne__(self, __value: object) -> bool:
        return False


any_typ = AnyType("*")


class BoolFilterClass:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "value_array": (any_typ),
                "bool_mask": ("BOOLEAN")
            },
            "optional": {}
        }

    RETURN_TYPES = (any_typ,)
    RETURN_NAMES = ("FILTERED_ARRAY")
    INPUT_IS_LIST = (True, True,)
    OUTPUT_IS_LIST = (True,)
    FUNCTION = "doit"

    CATEGORY = "BoolFilter"

    def doit(self, value_array, bool_mask, **kwargs):
        values = []
        for (value, toggle) in zip(value_array, bool_mask):
            if toggle:
                values.append(value)
        return values
