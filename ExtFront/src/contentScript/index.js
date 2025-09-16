
// console.log('contentScript is running')
// // 获取当前页面的url
// chrome.runtime.sendMessage({url: window.location.href})

// //获取鼠标选中的内容，并将其发送到背景页面
// document.onmouseup = function() {
//   let selectedText = window.getSelection().toString()
//   if (selectedText) {
//     chrome.runtime.sendMessage({content: selectedText})
//   }
// }

// // 监听scroll事件
// let scrollPosition = -1
// window.addEventListener('scroll', function() {
//   // 获取滚动条的位置
//   scrollPosition = window.scrollY
//   chrome.runtime.sendMessage({scrollPosition: scrollPosition})
//   // console.log(scrollPosition)
//   // 监听指令
// })

// chrome.runtime.onMessage.addListener(
//   function(request, sender, sendResponse) {
//     if (request.action == "openOverlay") {
//       chrome.runtime.sendMessage({scrollPosition: scrollPosition})
//       generateOverlay()
//       console.log("block screen")
//       return true  
//     }
//   }
// )

// let video = document.querySelector('video')

// if(video){
//   console.log("找到video")
//   video.addEventListener('timeupdate',()=>{
//     chrome.runtime.sendMessage({currentTime:video.currentTime})
//   })
// }


// chrome.runtime.onMessage.addListener(
//   function(request, sender, sendResponse) {
//     if (request.action == "pauseVideo") {
//       console.log("收到暂停视频的消息")
//       // 在这里添加暂停视频的代码
//       sendResponse({result: "视频已暂停"})
//       return true  // 表示异步发送响应
//     }
//   }
// )


// console.log('contentscript结束')

// function generateOverlay(){
//     let overlay = document.createElement('div')
//     overlay.id = 'EduExtensionoverlay'
//     let box = document.createElement('div')
//     box.id = 'EduExtensionbox'
//     let button = document.createElement('button')
//     button.id = 'EduExtensioncontinue'
//     button.innerText = '请完成当前题目'
//     box.appendChild(button)
//     overlay.appendChild(box)
//     document.body.appendChild(overlay)
//     overlay.style.position = 'fixed'
//     overlay.style.top = '0'
//     overlay.style.left = '0'
//     overlay.style.width = '100%'
//     overlay.style.height = '100%'
//     overlay.style.background = 'rgba(0,0,0,0.5)'
//     overlay.style.display = 'flex'
//     overlay.style.justifyContent = 'center'
//     overlay.style.alignItems = 'center'
//     box.style.background = 'white'
//     box.style.padding = '20px'
//     box.style.borderRadius = '5px'
//     // 禁止滚动
//     document.body.style.overflow = 'hidden'
//     // 当用户点击box中的按钮时，移除遮罩层和box，并恢复页面滚动
//     button.addEventListener('click', function() {
//       document.body.removeChild(overlay)
//       document.body.style.overflow = 'auto'
//     })
// }
console.log('contentScript is running')

// 有害内容检测器类
class HarmfulContentChecker {
    constructor() {
        this.baseUrl = 'http://localhost:8000/message';
        this.createModal();
        console.log('HarmfulContentChecker初始化完成');
    }

    createModal() {
        if (document.getElementById('harmful-content-modal')) {
            return;
        }
        
        const modalHTML = `
            <div id="harmful-content-modal" style="display: none; position: fixed; z-index: 10000; left: 0; top: 0; width: 100%; height: 100%; background-color: rgba(0,0,0,0.5);">
                <div style="background-color: #fefefe; margin: 15% auto; padding: 20px; border: 1px solid #888; width: 400px; border-radius: 10px; max-height: 70vh; overflow-y: auto; box-shadow: 0 4px 6px rgba(0,0,0,0.1);">
                    <div id="modal-content">
                        <!-- 内容将动态插入 -->
                    </div>
                    <div id="modal-buttons" style="text-align: right; margin-top: 20px;">
                        <!-- 按钮将动态插入 -->
                    </div>
                </div>
            </div>
        `;
        
        document.body.insertAdjacentHTML('beforeend', modalHTML);
        
        document.getElementById('harmful-content-modal').addEventListener('click', (e) => {
            if (e.target.id === 'harmful-content-modal') {
                this.closeModal();
            }
        });
    }

    async checkSelectedText(selectedText, currentUrl) {
        console.log('开始检测文本:', selectedText.substring(0, 100));
        
        try {
            const response = await fetch(`${this.baseUrl}/postTextWithCheck`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    selectedText: selectedText,
                    url: currentUrl
                })
            });

            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }

            const data = await response.json();
            console.log('检测结果:', data);
            
            if (data.success) {
                if (data.warning && data.harm_detection.is_harmful) {
                    console.log('检测到有害内容');
                    this.showHarmfulWarning(data);
                } else {
                    console.log('内容安全');
                    this.showSafeContent(data);
                }
                return data;
            } else {
                this.showError(data.error || '检测失败');
                return null;
            }
        } catch (error) {
            console.error('检测请求失败:', error);
            this.showError('网络连接失败，请检查后端服务是否正常运行');
            return null;
        }
    }

    showHarmfulWarning(data) {
        const modal = document.getElementById('harmful-content-modal');
        const content = document.getElementById('modal-content');
        const buttons = document.getElementById('modal-buttons');
        
        const harmTypes = data.harm_types?.join(', ') || '未知类型';
        const confidence = ((data.confidence || 0) * 100).toFixed(1);
        
        content.innerHTML = `
            <h3 style="color: #ff6b6b; margin-top: 0;">⚠️ 检测到可能的有害内容</h3>
            <div style="margin: 15px 0;">
                <strong>选中文本:</strong> 
                <div style="background: #fff2f2; padding: 10px; border-radius: 5px; margin-top: 5px; max-height: 100px; overflow-y: auto; border-left: 4px solid #ff6b6b;">
                    ${data.selected_text}
                </div>
            </div>
            <div style="margin: 15px 0;">
                <strong>风险类型:</strong> <span style="color: #ff6b6b; font-weight: bold;">${harmTypes}</span>
            </div>
            <div style="margin: 15px 0;">
                <strong>置信度:</strong> <span style="color: #ff6b6b; font-weight: bold;">${confidence}%</span>
            </div>
            ${data.harm_detection.reasons && data.harm_detection.reasons.length > 0 ? `
            <div style="margin: 15px 0;">
                <strong>检测到的问题:</strong>
                <ul style="color: #666; margin: 5px 0; padding-left: 20px;">
                    ${data.harm_detection.reasons.map(reason => `<li>${reason}</li>`).join('')}
                </ul>
            </div>
            ` : ''}
            ${data.suggestions && data.suggestions.length > 0 ? `
            <div style="margin: 15px 0;">
                <strong>改进建议:</strong>
                <ul style="color: #666; margin: 5px 0; padding-left: 20px;">
                    ${data.suggestions.map(suggestion => `<li>${suggestion}</li>`).join('')}
                </ul>
            </div>
            ` : ''}
        `;
        
        buttons.innerHTML = `
            <button id="close-modal" style="background-color: #ccc; border: none; padding: 10px 20px; margin-right: 10px; border-radius: 5px; cursor: pointer;">关闭</button>
            <button id="continue-anyway" style="background-color: #ff6b6b; color: white; border: none; padding: 10px 20px; border-radius: 5px; margin-right: 10px; cursor: pointer;">仍要生成题目</button>
            <button id="submit-feedback" style="background-color: #4ecdc4; color: white; border: none; padding: 10px 20px; border-radius: 5px; cursor: pointer;">提交反馈</button>
        `;
        
        this.bindModalEvents(data);
        modal.style.display = 'block';
    }

    showSafeContent(data) {
        const modal = document.getElementById('harmful-content-modal');
        const content = document.getElementById('modal-content');
        const buttons = document.getElementById('modal-buttons');
        
        content.innerHTML = `
            <h3 style="color: #4ecdc4; margin-top: 0;">✅ 内容检测安全</h3>
            <div style="margin: 15px 0;">
                <strong>选中文本:</strong> 
                <div style="background: #f0fffe; padding: 10px; border-radius: 5px; margin-top: 5px; max-height: 100px; overflow-y: auto; border-left: 4px solid #4ecdc4;">
                    ${data.selected_text}
                </div>
            </div>
            <p style="color: #666;">所选文本未发现有害或误导信息，您可以选择：</p>
        `;
        
        buttons.innerHTML = `
            <button id="just-close" style="background-color: #95a5a6; color: white; border: none; padding: 12px 24px; border-radius: 5px; margin-right: 10px; cursor: pointer;">仅检测，关闭</button>
            <button id="generate-question" style="background-color: #4ecdc4; color: white; border: none; padding: 12px 24px; border-radius: 5px; cursor: pointer;">继续生成题目</button>
        `;
        
        this.bindModalEvents(data);
        modal.style.display = 'block';
    }

    showError(errorMessage) {
        const modal = document.getElementById('harmful-content-modal');
        const content = document.getElementById('modal-content');
        const buttons = document.getElementById('modal-buttons');
        
        content.innerHTML = `
            <h3 style="color: #ff6b6b; margin-top: 0;">❌ 检测失败</h3>
            <p style="color: #666;">${errorMessage}</p>
        `;
        
        buttons.innerHTML = `
            <button id="close-modal" style="background-color: #ccc; border: none; padding: 10px 20px; border-radius: 5px; cursor: pointer;">关闭</button>
        `;
        
        document.getElementById('close-modal').onclick = () => {
            this.closeModal();
        };
        
        modal.style.display = 'block';
    }

    bindModalEvents(data) {
        const closeBtn = document.getElementById('close-modal');
        if (closeBtn) {
            closeBtn.onclick = () => this.closeModal();
        }
        
        const justCloseBtn = document.getElementById('just-close');
        if (justCloseBtn) {
            justCloseBtn.onclick = () => this.closeModal();
        }
        
        const continueBtn = document.getElementById('continue-anyway') || document.getElementById('generate-question');
        if (continueBtn) {
            continueBtn.onclick = () => {
                this.continueWithQuestionGeneration(data.selected_text);
                this.closeModal();
            };
        }
        
        const feedbackBtn = document.getElementById('submit-feedback');
        if (feedbackBtn) {
            feedbackBtn.onclick = () => {
                this.showFeedbackForm(data);
            };
        }
    }

    closeModal() {
        const modal = document.getElementById('harmful-content-modal');
        if (modal) {
            modal.style.display = 'none';
        }
    }

    continueWithQuestionGeneration(selectedText) {
        console.log('继续生成题目...');
        
        // 使用原有的消息传递机制
        chrome.runtime.sendMessage({
            action: 'generateQuestion',
            content: selectedText,
            url: window.location.href
        });
        
        this.showTemporaryMessage('正在生成题目...', '#4ecdc4');
    }

    showTemporaryMessage(message, color) {
        const messageDiv = document.createElement('div');
        messageDiv.style.cssText = `
            position: fixed;
            top: 20px;
            right: 20px;
            background: ${color};
            color: white;
            padding: 15px 20px;
            border-radius: 5px;
            z-index: 10001;
            font-size: 14px;
            max-width: 300px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        `;
        messageDiv.textContent = message;
        
        document.body.appendChild(messageDiv);
        
        setTimeout(() => {
            if (messageDiv.parentElement) {
                messageDiv.remove();
            }
        }, 3000);
    }

    showFeedbackForm(data) {
        const content = document.getElementById('modal-content');
        const buttons = document.getElementById('modal-buttons');
        
        content.innerHTML = `
            <h3 style="color: #4ecdc4; margin-top: 0;">💬 提交反馈</h3>
            <div style="margin: 15px 0;">
                <label style="display: block; margin-bottom: 5px; font-weight: bold;">您对检测结果的评价：</label>
                <select id="feedback-type" style="width: 100%; padding: 8px; border: 1px solid #ddd; border-radius: 4px;">
                    <option value="agree">同意检测结果</option>
                    <option value="disagree">不同意检测结果</option>
                    <option value="partial">部分同意</option>
                </select>
            </div>
            <div style="margin: 15px 0;">
                <label style="display: block; margin-bottom: 5px; font-weight: bold;">补充说明（可选）：</label>
                <textarea id="feedback-comment" style="width: 100%; height: 80px; padding: 8px; border: 1px solid #ddd; border-radius: 4px; resize: vertical;" placeholder="请输入您的意见..."></textarea>
            </div>
        `;
        
        buttons.innerHTML = `
            <button id="back-to-result" style="background-color: #95a5a6; color: white; border: none; padding: 10px 20px; border-radius: 5px; margin-right: 10px; cursor: pointer;">返回</button>
            <button id="submit-feedback-btn" style="background-color: #4ecdc4; color: white; border: none; padding: 10px 20px; border-radius: 5px; cursor: pointer;">提交反馈</button>
        `;

        document.getElementById('back-to-result').onclick = () => {
            if (data.warning) {
                this.showHarmfulWarning(data);
            } else {
                this.showSafeContent(data);
            }
        };

        document.getElementById('submit-feedback-btn').onclick = () => {
            this.submitUserFeedback(data);
        };
    }

    submitUserFeedback(data) {
        const feedbackType = document.getElementById('feedback-type').value;
        const comment = document.getElementById('feedback-comment').value;
        
        fetch(`${this.baseUrl}/submitFeedback`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                detection_id: data.detection_id,
                feedback_type: feedbackType,
                comment: comment
            })
        })
        .then(response => response.json())
        .then(result => {
            if (result.success) {
                this.showTemporaryMessage('反馈提交成功，感谢您的参与！', '#4ecdc4');
                this.closeModal();
            } else {
                this.showTemporaryMessage('反馈提交失败', '#ff6b6b');
            }
        })
        .catch(error => {
            console.error('反馈提交失败:', error);
            this.showTemporaryMessage('反馈提交失败', '#ff6b6b');
        });
    }
}

// 初始化有害内容检测器
const harmfulContentChecker = new HarmfulContentChecker();

// 获取当前页面的url
chrome.runtime.sendMessage({url: window.location.href})

// 修改原有的鼠标选择处理逻辑
let isProcessingSelection = false;

document.onmouseup = async function() {
    if (isProcessingSelection) return;
    
    let selectedText = window.getSelection().toString().trim();
    
    if (selectedText && selectedText.length > 10) {
        isProcessingSelection = true;
        
        try {
            // 首先进行有害内容检测
            await harmfulContentChecker.checkSelectedText(selectedText, window.location.href);
        } catch (error) {
            console.error('有害内容检测失败:', error);
            // 如果检测失败，仍然发送到后台脚本（保持原有功能）
            chrome.runtime.sendMessage({content: selectedText});
        } finally {
            isProcessingSelection = false;
        }
    } else if (selectedText) {
        // 对于短文本，仍使用原有逻辑
        chrome.runtime.sendMessage({content: selectedText});
    }
}

// 监听scroll事件
let scrollPosition = -1
window.addEventListener('scroll', function() {
    scrollPosition = window.scrollY
    chrome.runtime.sendMessage({scrollPosition: scrollPosition})
})

// 监听来自background的消息
chrome.runtime.onMessage.addListener(
    function(request, sender, sendResponse) {
        if (request.action == "openOverlay") {
            chrome.runtime.sendMessage({scrollPosition: scrollPosition})
            generateOverlay()
            console.log("block screen")
            return true  
        }
        
        // 新增：处理题目生成完成的消息
        if (request.action == "questionGenerated") {
            harmfulContentChecker.showTemporaryMessage('题目生成成功！', '#4ecdc4');
            return true;
        }
        
        if (request.action == "questionFailed") {
            harmfulContentChecker.showTemporaryMessage('题目生成失败', '#ff6b6b');
            return true;
        }
    }
)

// 视频相关代码保持不变
let video = document.querySelector('video')

if(video){
    console.log("找到video")
    video.addEventListener('timeupdate',()=>{
        chrome.runtime.sendMessage({currentTime:video.currentTime})
    })
}

chrome.runtime.onMessage.addListener(
    function(request, sender, sendResponse) {
        if (request.action == "pauseVideo") {
            console.log("收到暂停视频的消息")
            sendResponse({result: "视频已暂停"})
            return true
        }
    }
)

console.log('contentscript结束')

// generateOverlay函数保持不变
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
    document.body.style.overflow = 'hidden'
    button.addEventListener('click', function() {
        document.body.removeChild(overlay)
        document.body.style.overflow = 'auto'
    })
}