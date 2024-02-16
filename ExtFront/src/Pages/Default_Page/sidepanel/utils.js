// import {postTextMessage } from '../../../api/api.js'

const CreateNewPage = (page_url)=>{
    // 创建新页面
    chrome.tabs.create({url: page_url})
}

const GotoPage = (page_url)=>{
    // 跳转到新页面
    indow.location.href = page_url
}

const updateContent = (changes, namespace)=> {
    for (let key in changes) {
    if (key === 'content') {
        let storageChange = changes[key];
        this.content = storageChange.newValue;
    }
    }
}
// const SendContent = () =>{
//     postTextMessage(this.content).then(response => {
//     console.log(response.data)
//     }).catch(error => {
//     console.error(error)
//     })
// }
export const CaptureScreen = () => {
    // 屏幕截图功能
    let canvas = document.createElement('canvas');
    let ctx = canvas.getContext('2d');

    // 声明变量
    let startX, startY, endX, endY;

    document.addEventListener('mousedown', function(e) {
        // 记录鼠标按下的位置
        startX = e.pageX;
        startY = e.pageY;
    });

    document.addEventListener('mouseup', async function(e) {
        // 记录鼠标释放的位置
        endX = e.pageX;
        endY = e.pageY;

        // 设置canvas的宽度和高度为鼠标选定的范围
        canvas.width = endX - startX;
        canvas.height = endY - startY;

        // 获取屏幕的媒体流
        let stream = await navigator.mediaDevices.getDisplayMedia({video: true});
        let video = document.createElement('video');
        video.srcObject = stream;
        await new Promise(resolve => video.onplaying = resolve);
        
        // 将媒体流绘制到canvas上
        ctx.drawImage(video, startX, startY, endX - startX, endY - startY, 0, 0, endX - startX, endY - startY);

        // 将canvas上的图像转换为DataURL
        let url = canvas.toDataURL('image/png');

        // 创建一个新的<a>元素，设置它的href属性为DataURL，download属性为文件名
        let a = document.createElement('a');
        a.href = url;
        a.download = 'screenshot.png';

        // 模拟点击这个<a>元素，将截图保存到本地
        a.click();
    });
}

const moniterLearningProgress = () => {
      // 监听用户的学习进度
}
const popProblem = () => {
      // 弹出问题
}