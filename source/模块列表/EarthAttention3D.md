# EarthAttention3D

EarthAttention3D(dim, input_resolution, window_size, num_heads, qkv_bias=True, qk_scale=None, attn_drop=0.0, proj_drop=0.0)

具有地球位置偏置的三维窗口注意力机制。

**注意**

地球位置偏置（Earth Position Bias）根据窗口在地球表面的位置（纬度带）动态调整位置编码，以适应球面几何特性。不同纬度带的窗口使用不同的位置偏置参数。

**参数:**

- **dim** (*int*) – 输入通道数
- **input_resolution** (*tuple[int, int, int]*) – 输入空间分辨率 (pressure_levels, lat, lon)
- **window_size** (*tuple[int, int, int]*) – 窗口大小 (Wpl, Wlat, Wlon)
- **num_heads** (*int*) – 注意力头数量
- **qkv_bias** (*bool, optional*) – 是否在 QKV 上添加偏置，默认为 True
- **qk_scale** (*float, optional*) – 覆盖默认的 QK 缩放系数 (head_dim ** -0.5)，默认为 None
- **attn_drop** (*float, optional*) – 注意力权重的 dropout 比例，默认为 0.0
- **proj_drop** (*float, optional*) – 输出的 dropout 比例，默认为 0.0

**形状:**

- 输入 x: (B × num_lon, num_pl × num_lat, N, C)，其中 N = Wpl × Wlat × Wlon
- 输入 mask (可选): (num_lon, num_pl × num_lat, N, N)，值为 0 或 -∞
- 输出: (B × num_lon, num_pl × num_lat, N, C)

```
>>> attn = EarthAttention3D(
...     dim=192,
...     input_resolution=(13, 128, 256), 
...     window_size=(1, 8, 8),
...     num_heads=6
... )
>>> # num_pl=pressure_levels // window_size_1 = 13//1=13
>>> # num_lat=lat // window_size_2 = 128//8=16
>>> # num_lon=lon // window_size_3 = 256//8=32
>>> # 输入: (B*num_lon, num_pl*num_lat, Wpl*Wlat*Wlon, C)
>>> #      = (4*32, 13*16, 1*8*8, 192)
>>> #      = (128, 208, 64, 192)
>>> x = torch.randn(128, 208, 64, 192)
>>> out = attn(x)
>>> out.shape
torch.Size([128, 208, 64, 192])
```

