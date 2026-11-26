"""PDF 기반 질환별 운동 추천 로직."""

from data.exercise_data import EXERCISES


# 현재 운동 데이터베이스가 집중적으로 지원하는 다섯 가지 상태.
# 웹사이트에서 사용하던 기존 조건 문자열을 그대로 사용한다.
CONDITION_OPTIONS = [
    "어깨충돌증후군",
    "호흡/코어문제",
    "후천성 사경",
    "거북목",
    "익상견갑 질환",
]

GOAL_OPTIONS = [
    "통증 완화",
    "근력 강화",
    "유연성 향상",
    "자세 개선",
    "호흡 조절",
    "긴장 완화",
    "기능 향상",
    "관절 가동성 향상",
]

# 기존 화면의 주요 불편 부위 선택값을 유지한다.
PAIN_AREA_OPTIONS = ["허리", "어깨", "목", "가슴", "등", "몸통"]

# 여러 도구를 동시에 선택할 수 있도록 한다.
EQUIPMENT_OPTIONS = [
    "도구 없음",
    "매트",
    "밴드",
    "의자",
    "수건",
    "폼롤러",
    "벽",
    "테이블",
    "침대 또는 벤치",
]


def _equipment_matches(exercise, available_equipment):
    """운동에 반드시 필요한 도구가 모두 준비되었는지 확인한다.

    required_equipment가 빈 목록이면 별도 도구 없이 수행할 수 있다.
    도구가 필요한 운동은 사용자가 선택한 도구에 필수 도구가 모두 포함되어야 한다.
    """
    required = set(exercise.get("required_equipment", []))
    available = set(available_equipment or [])

    # '도구 없음'은 실제 도구 목록이 비어 있다는 뜻이다.
    if "도구 없음" in available:
        available.remove("도구 없음")

    return required.issubset(available)


def _body_matches(exercise, pain_area):
    """운동 부위와 사용자가 선택한 불편 부위가 관련되는지 확인한다."""
    if not pain_area:
        return False

    body = exercise.get("body", "")
    body_parts = [part.strip() for part in body.split("/")]

    return pain_area in body_parts or pain_area in body


def recommend_exercises(
    condition,
    goal=None,
    equipment=None,
    pain_area=None,
    limit=8,
):
    """선택한 상태에 해당하는 운동만 추린 뒤 목표·부위 적합도로 정렬한다.

    질환/상태 일치는 필수 조건이다.
    필수 도구가 준비되지 않은 운동은 추천하지 않는다.
    기존 코드와의 호환을 위해 equipment에 문자열 하나가 전달되어도 처리한다.
    """
    if condition not in CONDITION_OPTIONS:
        return []

    if isinstance(equipment, str):
        available_equipment = [] if equipment == "도구 없음" else [equipment]
    else:
        available_equipment = list(equipment or [])

    scored = []

    for index, exercise in enumerate(EXERCISES):
        if condition not in exercise.get("conditions", []):
            continue

        if not _equipment_matches(exercise, available_equipment):
            continue

        score = 10  # 상태 일치 기본 점수

        if goal and goal in exercise.get("goals", []):
            score += 3

        if _body_matches(exercise, pain_area):
            score += 2

        # 점수가 같으면 PDF에 정리된 운동 순서를 유지한다.
        scored.append((score, index, exercise))

    scored.sort(key=lambda item: (-item[0], item[1]))

    if limit is None:
        return [item[2] for item in scored]

    return [item[2] for item in scored[:max(1, int(limit))]]


def get_exercise_by_korean_name(korean_name):
    """한글 운동명으로 운동 데이터를 찾는다."""
    return next(
        (item for item in EXERCISES if item.get("korean") == korean_name),
        None,
    )
