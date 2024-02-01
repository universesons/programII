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
chrome.runtime.sendMessage({url: window.location.href})

//获取鼠标选中的内容，并将其发送到背景页面
document.onmouseup = function() {
  let selectedText = window.getSelection().toString()
  if (selectedText) {
    chrome.runtime.sendMessage({content: selectedText})
  }
};

let scrollPosition = -1
// 监听scroll事件
window.addEventListener('scroll', function() {
  // 获取滚动条的位置
  scrollPosition = window.scrollY
  chrome.runtime.sendMessage({scrollPosition: scrollPosition})
  console.log(scrollPosition)
  if(scrollPosition == 1000){
    // 测试得知，不能是一个值，得是一个范围
    let overlay = document.createElement('div');
    overlay.id = 'EduExtensionoverlay';
    let box = document.createElement('div');
    box.id = 'EduExtensionbox';
    let button = document.createElement('button');
    button.id = 'EduExtensioncontinue';
    button.innerText = '请完成当前题目';
    box.appendChild(button);
    overlay.appendChild(box);
    document.body.appendChild(overlay);
    overlay.style.position = 'fixed';
    overlay.style.top = '0';
    overlay.style.left = '0';
    overlay.style.width = '100%';
    overlay.style.height = '100%';
    overlay.style.background = 'rgba(0,0,0,0.5)';
    overlay.style.display = 'flex';
    overlay.style.justifyContent = 'center';
    overlay.style.alignItems = 'center';
    box.style.background = 'white';
    box.style.padding = '20px';
    box.style.borderRadius = '5px';
    // 禁止滚动
    document.body.style.overflow = 'hidden';
    // 当用户点击box中的按钮时，移除遮罩层和box，并恢复页面滚动
    button.addEventListener('click', function() {
      document.body.removeChild(overlay);
      document.body.style.overflow = 'auto';
    });
  }
})

// chrome.runtime.onMessage.addListener(
//   function(request, sender, sendResponse) {
//     if (request.action === 'scrollbarPosition') {
//       sendResponse({scrollbarPosition: window.scrollY});
//       window.addEventListener('scroll', function() {
//         chrome.runtime.sendMessage({scrollbarPosition: window.scrollY});
//         console.log(window.scrollY)
//       })
//       return true; 
//     }
//   }
// );


// // 不知道为什么不能用？
// chrome.runtime.onMessage.addListener((request,sender,sendResponse)=>{
//     if(request.action == "openOverlay")
//     console.log('test')
//   }
// )


console.log('contentscript结束')