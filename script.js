// 1) HTML에서 필요한 요소들을 id로 찾아옵니다.
//    - id 값은 index.html에 적혀 있는 것과 정확히 같아야 합니다.
const nameInput = document.getElementById("nameInput");
const startButton = document.getElementById("startButton");
const messageArea = document.getElementById("messageArea");

// 2) 화면에 메시지를 보여주는 함수입니다.
//    text: 보여줄 문구, type: "success" 또는 "warning"
function showMessage(text, type) {
  // 메시지 영역을 못 찾았다면 그냥 빠져나옵니다. (방어 코드)
  if (!messageArea) return;

  // 이전 메시지를 지우고 새 메시지 박스를 만듭니다.
  messageArea.innerHTML = "";
  const messageBox = document.createElement("div");

  // CSS의 .message 와 .message.success / .message.warning 이 함께 적용되도록
  // 기본 클래스 "message" 와 종류(type)를 같이 넣어줍니다.
  messageBox.className = "message " + type;
  messageBox.textContent = text;
  messageArea.appendChild(messageBox);
}

// 3) "실습 시작" 버튼을 눌렀을 때 실행되는 함수입니다.
function handleStartClick() {
  // 입력창을 못 찾았다면 안전하게 종료합니다. (방어 코드)
  if (!nameInput) return;

  // 입력값 앞뒤 공백을 제거합니다.
  const name = nameInput.value.trim();

  if (name) {
    // 이름이 입력된 경우: 환영 메시지(성공)
    showMessage(`${name}님, 환영합니다! AI 협업 개발 실습을 시작합니다.`, "success");
  } else {
    // 이름이 비어 있는 경우: 경고 메시지
  showMessage("이름을 입력한 뒤 다시 시도해 주세요", "warning");
}
}

// 4) 버튼이 존재할 때만 클릭 이벤트를 연결합니다. (방어 코드)
if (startButton) {
  startButton.addEventListener("click", handleStartClick);
} else {
  // 버튼을 못 찾으면 개발자가 알 수 있게 콘솔에 안내합니다.
  console.warn("startButton 요소를 찾을 수 없습니다. index.html의 id를 확인하세요.");
}
