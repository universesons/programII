console.log('contentScript is running')
//这一段是为了读取网页获取信息
// document.addEventListener('mouseup', function(e) {
//   var selectedText = window.getSelection().toString();
//   console.log(selectedText);
//   window.postMessage({type: 'getSelectedText', selectedText: selectedText}, '*');
//   if (selectedText) {
//       showControlBar(e, selectedText);
//   }
// });
// //暂时不知道
// function sendtext(selectedText) {
//   this.$store.dispatch('changetext',selectedText)
// }
// function showControlBar(e, selectedText) {
//   var controlBar = document.createElement("div");
//   controlBar.innerHTML = `
//       <button onclick="copyToClipboard('${selectedText}')">复制</button>
//       <button onclick="translateText('${selectedText}')">翻译</button>
//   `;
//   controlBar.style.position = "absolute";
//   controlBar.style.top = e.clientY + "px";
//   controlBar.style.left = e.clientX + "px";
//   controlBar.style.backgroundColor = "white";
//   controlBar.style.border = "1px solid black";
//   document.body.appendChild(controlBar);

//   // 点击文档其他地方时隐藏控制栏
//   document.addEventListener('click', function(event) {
//       if (event.target !== controlBar) {
//           controlBar.style.display = "none";
//       }
//   });
// }

// function copyToClipboard(text) {
//   // 实现复制到剪贴板的逻辑
// }

// function translateText(text) {
//   // 实现翻译文本的逻辑
// }

// var selection = window.getSelection();
// var range = selection.getRangeAt(0);
// var newNode = document.createElement("span");
// newNode.setAttribute(
//    "style",
//    "background-color: yellow; display: inline;"
// );
// range.surroundContents(newNode);
// chrome.runtime.sendMessage({selectedText: selectedText}, function(response) {
//     console.log(response);
//   });
//   chrome.runtime.onMessage.addListener(
//     function(request, sender, sendResponse) {
//       console.log(request.selectedText);
//       sendResponse({farewell: "goodbye"});
//     });

// 获取当前页面的url
chrome.runtime.sendMessage({url: window.location.href});

//获取鼠标选中的内容，并将其发送到背景页面
document.onmouseup = function() {
  let selectedText = window.getSelection().toString();
  if (selectedText) {
    chrome.runtime.sendMessage({content: selectedText});
  }
};

console.log('contentscript结束')