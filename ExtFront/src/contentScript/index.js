
console.log('contentScript is running')
// 获取当前页面的url
chrome.runtime.sendMessage({url: window.location.href})

//获取鼠标选中的内容，并将其发送到背景页面
document.onmouseup = function() {
  let selectedText = window.getSelection().toString()
  if (selectedText) {
    chrome.runtime.sendMessage({content: selectedText})
  }
}

// 监听scroll事件
let scrollPosition = -1
window.addEventListener('scroll', function() {
  // 获取滚动条的位置
  scrollPosition = window.scrollY
  chrome.runtime.sendMessage({scrollPosition: scrollPosition})
  // console.log(scrollPosition)
  // 监听指令
})

chrome.runtime.onMessage.addListener(
  function(request, sender, sendResponse) {
    if (request.action == "openOverlay") {
      chrome.runtime.sendMessage({scrollPosition: scrollPosition})
      generateOverlay()
      console.log("block screen")
      return true  
    }
  }
)

let video = document.querySelector('video')

if(video){
  console.log("找到video")
  video.addEventListener('timeupdate',()=>{
    chrome.runtime.sendMessage({currentTime:video.currentTime})
  })
}

// chrome.runtime.onMessage.addListener(
//   function(request, sender, sendResponse) {
//     if (request.action == "pauseVideo") {
//       console.log("收到暂停视频的消息")
//       video.pause()
//     }
//   }
// )

chrome.runtime.onMessage.addListener(
  function(request, sender, sendResponse) {
    if (request.action == "pauseVideo") {
      console.log("收到暂停视频的消息")
      // 在这里添加暂停视频的代码
      sendResponse({result: "视频已暂停"})
      return true  // 表示异步发送响应
    }
  }
)


console.log('contentscript结束')

function generateOverlay(){
    let overlay = document.createElement('div')
    overlay.id = 'EduExtensionoverlay'
    let box = document.createElement('div')
    box.id = 'EduExtensionbox'
    let button = document.createElement('button')
    button.id = 'EduExtensioncontinue'
    button.innerText = '请完成当前题目'
    box.appendChild(button)
    overlay.appendChild(box)
    document.body.appendChild(overlay)
    overlay.style.position = 'fixed'
    overlay.style.top = '0'
    overlay.style.left = '0'
    overlay.style.width = '100%'
    overlay.style.height = '100%'
    overlay.style.background = 'rgba(0,0,0,0.5)'
    overlay.style.display = 'flex'
    overlay.style.justifyContent = 'center'
    overlay.style.alignItems = 'center'
    box.style.background = 'white'
    box.style.padding = '20px'
    box.style.borderRadius = '5px'
    // 禁止滚动
    document.body.style.overflow = 'hidden'
    // 当用户点击box中的按钮时，移除遮罩层和box，并恢复页面滚动
    button.addEventListener('click', function() {
      document.body.removeChild(overlay)
      document.body.style.overflow = 'auto'
    })
}

// chrome.runtime.onMessage.addListener( 
//   function (request) {
//     if (request.action == "openOverlay"){
//       console.log("受大盘")
//     }
//   }
// )
