/** Presentation wording only; preserve the underlying research and cycle positions. */
export const rotationWording = (text: string) => text.replace(/研究观察窗|观察窗/g, '预计时间窗').replace(/拿租者/g, '相关公司');
const shortNames: Record<string, string> = {
  C30: '光模块', C31: '光芯片', C32: '硅光', C33: 'CPO', C34: '光 DSP', C35: '交换互联',
  C36: 'AEC', C37: '连接器', C38: '光纤光缆', C39: 'PCB', C40: 'CCL', C41: 'PCB 设备',
  C48: '燃气轮机', C49: '变压器', C50: '取向硅钢', C51: '中压配电', C52: '并网容量',
  C53: '核燃料', C54: '电缆与铜', C55: 'HVDC', C56: '输变电出口',
};
export const rotationName = (row: { id: string; name: string }) => shortNames[row.id] ?? row.name;
