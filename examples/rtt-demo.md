# RTT 对网络队列积压的影响

## 核心内容

假设发送速率为 200 Mbps，瓶颈容量突然下降至 100 Mbps，发送方经过一个 RTT 才完成速率调整。忽略丢包、已有队列以及其他流量，额外积压为 Q = max(R − C, 0) × RTT，额外排队时延为 Q / C（采用一致的单位）。

## 交互式理解

以下为简化理论示例，并非论文实测数据。采用十进制 MB。

```visualization
<div class="rtt-card">
<style>
.rtt-card .metrics{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px;margin:15px 0}.rtt-card .metrics output{display:block;font-size:clamp(22px,4vw,36px);font-weight:650}.rtt-card .row{display:flex;justify-content:space-between;gap:12px}.rtt-card .track{height:18px;background:#edf0f2;border-radius:8px;overflow:hidden;margin:4px 0 12px}.rtt-card .fill{height:100%;border-radius:8px;background:#0d9488}.rtt-card .ref{background:#d97706}.rtt-card small{color:#66717b}
</style>
<h3>RTT 与额外队列积压</h3>
<label class="row">网络 RTT <output class="rtt-value">50 ms</output></label>
<input aria-label="网络 RTT（毫秒）" type="range" min="10" max="300" step="1" value="50">
<div class="row"><small>10 ms</small><small>150 ms</small><small>300 ms</small></div>
<div class="metrics"><div>额外积压数据量<output class="queue">0.63 MB</output></div><div>额外排队时延<output class="delay">50 ms</output></div></div>
<div class="row"><span>参考 RTT（200 ms）</span><span>2.50 MB</span></div><div class="track"><div class="fill ref" style="width:66.67%"></div></div>
<div class="row"><span>当前设置</span><output class="current">0.63 MB</output></div><div class="track"><div class="fill active" style="width:16.67%"></div></div>
<small>简化理论示例，非论文实测数据。假设反馈与调速耗时恰为一个 RTT。</small>
</div>
<script>
(()=>{const root=document.currentScript.closest('.visualization');const s=root.querySelector('input');function update(){const r=Number(s.value), q=100*r/8000;root.querySelector('.rtt-value').textContent=r+' ms';root.querySelector('.queue').textContent=q.toFixed(2)+' MB';root.querySelector('.delay').textContent=r+' ms';root.querySelector('.current').textContent=q.toFixed(2)+' MB';root.querySelector('.active').style.width=(r/300*100)+'%';}s.addEventListener('input',update);update();})();
</script>
```

## 个人总结与思考

<!-- 用户填写 -->
