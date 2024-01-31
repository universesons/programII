console.log('background is running')


/*点击插件图标后跳转到sidePanel*/
chrome.sidePanel
  .setPanelBehavior({ openPanelOnActionClick: true })
  .catch((error) => console.error(error));

chrome.tabs.onUpdated.addListener(async (tabId, info, tab) => {
  if (!tab.url) return;
  const url = new URL(tab.url);
    await chrome.sidePanel.setOptions(
    {
      tabId,
      path: 'sidepanel.html',
      enabled: true
    }
    );
});

//接收contentscript消息，并将其存储在chrome.storage中
chrome.runtime.onMessage.addListener(function(message, sender, sendResponse) {
  chrome.storage.local.set({content: message.content});
});


//url相关
let currentUrl = '';

chrome.runtime.onMessage.addListener(
  function(request, sender, sendResponse) {
    if (request.url) {
      currentUrl = request.url;
      console.log(currentUrl);
    }
    if (request.action === 'getUrl') {
      sendResponse({url: currentUrl});
    }
    return true;  // 这将使 sendResponse 函数在监听器返回后仍然有效
});