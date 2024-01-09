console.log('background is running')

// 这段代码没看
chrome.runtime.onMessage.addListener((request) => {
  if (request.type === 'COUNT') {
    console.log('background has received a message from popup, and count is ', request?.count)
  }
})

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
