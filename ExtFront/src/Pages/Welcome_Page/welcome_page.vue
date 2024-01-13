<template>
    <button @click="handleClick('../../../newtab.html')">登录</button>
    <button @click="gotoPage('../../../sidePanel_second')">免登录</button>
</template>

<script>
export default {
methods: {
    handleClick(page_url) {
    chrome.tabs.create({url: page_url});
    },
    gotoPage(page_url){
        window.location.href = page_url;
    }
}
}
</script>
<style scoped>

</style>