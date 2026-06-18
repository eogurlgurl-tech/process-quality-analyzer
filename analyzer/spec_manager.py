"""
Spec Manager

TXT에서 읽은 Spec 관리
사용자 수정 Spec 관리
원본 Spec 복원
"""

from copy import deepcopy


class SpecManager:

    def __init__(self):

        self.original_spec = {}

        self.current_spec = {}

    # --------------------------
    # TXT에서 읽은 Spec 저장
    # --------------------------

    def load_from_txt(self, spec):

        self.original_spec = deepcopy(spec)

        self.current_spec = deepcopy(spec)

    # --------------------------
    # 현재 Spec 반환
    # --------------------------

    def get_spec(self):

        return self.current_spec

    # --------------------------
    # Spec 수정
    # --------------------------

    def update_spec(self, item, lsl=None, usl=None):

        if item not in self.current_spec:
            return

        if lsl is not None:
            self.current_spec[item]["LSL"] = float(lsl)

        if usl is not None:
            self.current_spec[item]["USL"] = float(usl)

    # --------------------------
    # 원본 Spec 복원
    # --------------------------

    def restore(self):

        self.current_spec = deepcopy(self.original_spec)

    # --------------------------
    # 특정 Spec 조회
    # --------------------------

    def get(self, item):

        return self.current_spec.get(item)
