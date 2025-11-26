import streamlit as st
from dataclasses import dataclass

# --------- 데이터 모델 ---------
@dataclass
class BrideProfile:
    face_shape: str
    body_shape: str
    height: str
    skin_tone: str
    style_pref: str


# --------- 추천 로직 함수들 ---------
def recommend_bouquet(profile: BrideProfile) -> str:
    parts = []

    if profile.face_shape == "둥근형":
        parts.append("세로 라인이 살아있는 오벌형 또는 드롭형 부케가 잘 어울립니다.")
    elif profile.face_shape == "긴형":
        parts.append("라운드형 또는 퍼지는 형태의 부케가 얼굴 비율을 안정적으로 보이게 합니다.")
    elif profile.face_shape == "계란형":
        parts.append("대부분의 부케가 잘 어울리며, 클래식 라운드 부케가 특히 잘 맞습니다.")
    elif profile.face_shape == "역삼각형":
        parts.append("아래로 떨어지는 드롭형·캐스케이드형 부케가 균형을 잡아줍니다.")
    elif profile.face_shape == "사각형":
        parts.append("부드러운 라운드형이나 내추럴 와일드부케가 각을 완화시킵니다.")

    if profile.height == "150cm대":
        parts.append("부케는 작은 사이즈로 상체를 가리지 않는 것이 좋습니다.")
    elif profile.height == "170cm 이상":
        parts.append("볼륨감 있는 부케나 길게 떨어지는 디자인도 잘 어울립니다.")

    if profile.body_shape in ["하체 통통형", "균형 잡힌 체형"]:
        parts.append("허리선 위에서 부케를 드는 것이 전체 비율을 슬림하게 보이게 해줍니다.")
    elif profile.body_shape in ["상체 통통형", "통통한 체형"]:
        parts.append("적당한 볼륨감이 있는 부케가 상·하체 균형을 잡아줍니다.")

    if profile.style_pref == "러블리":
        parts.append("코랄·핑크·아이보리 컬러와 로맨틱 플라워 조합이 잘 어울립니다.")
    elif profile.style_pref == "클래식":
        parts.append("아이보리·화이트 중심의 우아한 클래식 장미 부케를 추천합니다.")
    elif profile.style_pref == "모던":
        parts.append("화이트+그린 포인트의 미니멀 모노톤 부케가 잘 어울립니다.")
    elif profile.style_pref == "내추럴":
        parts.append("그린 잎을 활용한 내추럴 와일드 부케가 잘 맞습니다.")
    elif profile.style_pref == "럭셔리":
        parts.append("크리미 화이트, 샴페인 계열의 풍성한 럭셔리 부케를 추천합니다.")

    return " ".join(parts)


def recommend_dress(profile: BrideProfile) -> str:
    parts = []

    if profile.body_shape == "마른 체형":
        parts.append("슬림머메이드나 H라인 드레스가 잘 어울립니다.")
    elif profile.body_shape == "균형 잡힌 체형":
        parts.append("A라인부터 머메이드 라인까지 대부분 잘 소화할 수 있습니다.")
    elif profile.body_shape == "상체 통통형":
        parts.append("브이넥, 오프숄더, 소매 있는 디자인이 상체를 정리해 줍니다.")
    elif profile.body_shape == "하체 통통형":
        parts.append("허리선 위에서 퍼지는 A라인 드레스가 하체를 자연스럽게 커버합니다.")
    elif profile.body_shape == "글래머형":
        parts.append("바디라인을 살린 머메이드 실루엣이 볼륨감을 아름답게 표현합니다.")
    elif profile.body_shape == "통통한 체형":
        parts.append("허리선을 강조한 A라인 또는 엠파이어 라인이 잘 어울립니다.")

    if profile.height == "150cm대":
        parts.append("허리선이 높은 디자인이 전체 비율을 잘 살려줍니다.")
    elif profile.height == "170cm 이상":
        parts.append("롱트레인이나 풍성한 스커트도 자연스럽게 어울립니다.")

    if profile.face_shape in ["둥근형", "사각형"]:
        parts.append("브이넥이나 U넥처럼 세로 라인이 있는 네크라인이 잘 맞습니다.")
    elif profile.face_shape == "긴형":
        parts.append("보트넥처럼 가로 라인의 네크라인이 균형을 잡아줍니다.")

    if profile.style_pref == "러블리":
        parts.append("레이스, 튤 스커트 등 로맨틱한 디테일이 잘 어울립니다.")
    elif profile.style_pref == "클래식":
        parts.append("새틴 소재의 깔끔한 A라인이 클래식함을 잘 보여줍니다.")
    elif profile.style_pref == "모던":
        parts.append("군더더기 없는 실루엣과 심플한 머메이드가 잘 맞습니다.")
    elif profile.style_pref == "내추럴":
        parts.append("쉬폰과 드레이프가 자연스럽게 흐르는 디자인이 좋습니다.")
    elif profile.style_pref == "럭셔리":
        parts.append("비즈·자수 등 디테일이 풍부한 럭셔리 드레스를 추천합니다.")

    return " ".join(parts)


def recommend_makeup(profile: BrideProfile) -> str:
    parts = []

    if profile.skin_tone == "밝은 피부톤":
        parts.append("코랄·로즈 계열로 혈색을 살리는 메이크업이 좋습니다.")
    elif profile.skin_tone == "중간 피부톤":
        parts.append("피치·코랄·브라운 음영이 잘 어울립니다.")
    elif profile.skin_tone == "건강한/탠 피부톤":
        parts.append("브론저와 브릭·로즈 립으로 건강한 무드를 강조하세요.")

    if profile.face_shape == "둥근형":
        parts.append("광대와 턱선 쉐이딩으로 슬림한 느낌을 줄 수 있습니다.")
    elif profile.face_shape == "긴형":
        parts.append("블러셔를 옆으로 넓게 넣어 얼굴 비율을 줄여줍니다.")
    elif profile.face_shape == "사각형":
        parts.append("턱 라인을 부드럽게 쉐이딩하고, 아이라인은 직선적이지 않게 연출하세요.")

    if profile.style_pref == "러블리":
        parts.append("맑은 톤의 광피부와 로즈립이 잘 어울립니다.")
    elif profile.style_pref == "클래식":
        parts.append("또렷한 아이라인과 로즈·레드 립이 잘 맞습니다.")
    elif profile.style_pref == "모던":
        parts.append("음영 중심의 누드톤 메이크업이 잘 어울립니다.")
    elif profile.style_pref == "내추럴":
        parts.append("수수한 속눈썹과 자연스러운 피부 표현이 좋습니다.")
    elif profile.style_pref == "럭셔리":
        parts.append("글리터 포인트와 볼륨 있는 속눈썹을 추천합니다.")

    return " ".join(parts)


# --------- Streamlit UI ---------
def main():
    st.set_page_config(page_title="부케 프롬프트", page_icon="💐")

    st.title("💐 부케 프롬프트")
    st.write("얼굴형·체형·피부톤 기반으로 어울리는 **부케·드레스·메이크업**을 추천합니다!")

    with st.sidebar:
        st.header("신부 프로필 입력")

        face_shape = st.selectbox("얼굴형", ["둥근형", "긴형", "계란형", "역삼각형", "사각형"])
        body_shape = st.selectbox("체형", ["마른 체형", "균형 잡힌 체형", "상체 통통형", "하체 통통형", "글래머형", "통통한 체형"])
        height = st.selectbox("키", ["150cm대", "160~164cm", "165~169cm", "170cm 이상"])
        skin_tone = st.selectbox("피부톤", ["밝은 피부톤", "중간 피부톤", "건강한/탠 피부톤"])
        style_pref = st.selectbox("선호 스타일", ["러블리", "클래식", "모던", "내추럴", "럭셔리"])

        generate = st.button("✨ 추천 받기")

    if generate:
        profile = BrideProfile(face_shape, body_shape, height, skin_tone, style_pref)

        st.subheader("👰 신부 프로필 요약")
        st.write(f"- 얼굴형: {profile.face_shape}")
        st.write(f"- 체형: {profile.body_shape}")
        st.wri

