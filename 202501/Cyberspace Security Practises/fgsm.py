import torch
import torch.nn as nn
import torchvision
import torchvision.transforms as transforms
from torchvision import models
import matplotlib.pyplot as plt
import numpy as np
import os
import json

# 设置matplotlib支持中文显示
plt.rcParams['font.sans-serif'] = ['SimHei', 'Arial Unicode MS']  # 优先使用SimHei，如果系统没有则尝试Arial Unicode MS
plt.rcParams['axes.unicode_minus'] = False

IMAGENET_CLASS_INDEX_FILE = 'imagenet_class_index.json'
imagenet_idx_to_name = {}

# 尝试加载 ImageNet 类别映射文件
if os.path.exists(IMAGENET_CLASS_INDEX_FILE):
    with open(IMAGENET_CLASS_INDEX_FILE, 'r', encoding='utf-8') as f:
        class_idx = json.load(f)
    imagenet_idx_to_name = {int(key): value[1] for key, value in class_idx.items()}
    print(f"成功加载 ImageNet 类别映射文件: {IMAGENET_CLASS_INDEX_FILE}")

def get_imagenet_class_name(idx):
    return imagenet_idx_to_name.get(idx, f"未知类别 ({idx})")


# 1. 加载预训练模型和数据集

# 设备配置
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print(f"使用设备: {device}")

# 加载预训练的ResNet50模型
model = models.resnet50(weights=models.ResNet50_Weights.IMAGENET1K_V1)
model.eval()  # 设置为评估模式，关闭Dropout和Batch Normalization
model.to(device)
print("ResNet50模型加载成功并设置为评估模式。")

# 加载CIFAR-10数据集，并准备用于ImageNet预训练模型的输入
# 因为ResNet50是在ImageNet上训练的，所以我们需要将CIFAR-10图像转换为ImageNet的尺寸和归一化方式
transform = transforms.Compose([
    transforms.Resize(256),  # 调整大小
    transforms.CenterCrop(224),  # 中心裁剪
    transforms.ToTensor(),  # 转换为Tensor
    # ImageNet的均值和标准差用于归一化
    transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
])

testset = torchvision.datasets.CIFAR10(root='./data', train=False,
                                       download=True, transform=transform)

# 定义epsilon值列表
epsilons = [0.0, 0.01, 0.03, 0.05, 0.1, 0.15]

# 定义要测试的图像数量
num_images_to_test = 3

# 随机选择要测试的图像索引
test_indices = np.random.choice(len(testset), num_images_to_test, replace=False)

# 获取CIFAR-10的类别名称
classes_cifar10 = ('plane', 'car', 'bird', 'cat', 'deer',
                   'dog', 'frog', 'horse', 'ship', 'truck')

print(f"\n将对 {num_images_to_test} 张图像进行FGSM攻击，测试的epsilon值包括: {epsilons}")

# 用于存储所有攻击结果的列表，方便最后汇总打印
all_attack_results = []
# 用于存储原始图像及其初始预测，以便可视化
original_images_for_plot = []


# 2. 定义FGSM攻击函数
def fgsm_attack(image, epsilon, data_grad):
    """
    FGSM 攻击函数
    Args:
        image (Tensor): 原始图像
        epsilon (float): 扰动强度
        data_grad (Tensor): 损失函数关于输入图像的梯度
    Returns:
        Tensor: 对抗样本
    """
    # 收集梯度的符号
    sign_data_grad = data_grad.sign()
    # 创建对抗样本
    perturbed_image = image + epsilon * sign_data_grad
    # 将对抗样本裁剪到[0, 1]范围（在归一化之前）针对ImageNet的归一化范围进行大致裁剪，确保像素值在合理范围内
    perturbed_image = torch.clamp(perturbed_image, -2.5, 2.5)
    return perturbed_image


# 逆归一化函数，用于可视化
def unnormalize(tensor):
    mean = torch.tensor([0.485, 0.456, 0.406]).to(device)
    std = torch.tensor([0.229, 0.224, 0.225]).to(device)
    # 将均值和标准差的维度调整为 (C, 1, 1)，以便与图像张量 (C, H, W) 进行广播操作
    mean = mean.view(3, 1, 1)
    std = std.view(3, 1, 1)
    # 执行逆归一化操作，这里不再使用原地修改，而是创建新的张量
    unnorm_tensor = tensor * std + mean
    return unnorm_tensor


# 图像显示函数
def imshow(img, title=None):
    img = img.detach().cpu().numpy().transpose((1, 2, 0))  # 转换为 (H, W, C)
    img = np.clip(img, 0, 1)  # 裁剪到[0, 1]范围
    plt.imshow(img)
    if title:
        plt.title(title)
    plt.axis('off')


# 遍历选定的每张图像
for i, idx in enumerate(test_indices):
    original_image, original_label = testset[idx]
    current_image = original_image.unsqueeze(0).to(device)
    current_label_cifar10 = torch.tensor([original_label]).to(device)

    print(f"\n--- 攻击图像 {i + 1} (原始CIFAR-10类别: {classes_cifar10[current_label_cifar10.item()]}) ---")

    # 确保当前图像可以计算梯度
    current_image.requires_grad = True

    # 前向传播，获取原始图像的预测结果
    output_original = model(current_image)
    _, initial_pred_imagenet_idx = torch.max(output_original.data, 1)
    initial_pred_imagenet_name = get_imagenet_class_name(initial_pred_imagenet_idx.item())
    print(
        f"  模型对原始图像的初始预测类别 (ImageNet): {initial_pred_imagenet_name} (ID: {initial_pred_imagenet_idx.item()})")

    # 存储原始图像信息
    original_images_for_plot.append({
        'image_tensor': current_image.detach().cpu().squeeze(0),  # 移除批次维度
        'cifar10_label': classes_cifar10[current_label_cifar10.item()],
        'initial_imagenet_pred_name': initial_pred_imagenet_name,
        'initial_imagenet_pred_idx': initial_pred_imagenet_idx.item()
    })

    # 定义损失函数 (交叉熵损失)
    loss = nn.CrossEntropyLoss()

    # 计算损失
    cost = loss(output_original, current_label_cifar10)

    # 清零模型梯度
    model.zero_grad()

    # 反向传播，计算损失关于原始图像的梯度
    cost.backward()

    # 获取输入图像的梯度
    data_grad = current_image.grad.data

    # 遍历不同的epsilon值进行攻击
    for eps in epsilons:
        # 生成对抗样本
        perturbed_image = fgsm_attack(current_image, eps, data_grad)

        # 评估对抗样本
        output_adv = model(perturbed_image)
        _, final_pred_imagenet_idx = torch.max(output_adv.data, 1)
        final_pred_imagenet_name = get_imagenet_class_name(final_pred_imagenet_idx.item())

        # 判断攻击是否成功（预测类别是否改变）
        attack_success = (final_pred_imagenet_idx.item() != initial_pred_imagenet_idx.item())

        print(f"  --- Epsilon: {eps:.2f} ---")
        print(
            f"  模型对对抗样本的最终预测类别 (ImageNet): {final_pred_imagenet_name} (ID: {final_pred_imagenet_idx.item()})")
        print(f"  攻击成功: {attack_success}")

        # 存储结果，包括对抗样本的tensor，以便可视化
        all_attack_results.append({
            'image_idx': i + 1,
            'epsilon': eps,
            'original_cifar10_label': classes_cifar10[current_label_cifar10.item()],
            'initial_imagenet_pred_name': initial_pred_imagenet_name,
            'initial_imagenet_pred_idx': initial_pred_imagenet_idx.item(),
            'final_imagenet_pred_name': final_pred_imagenet_name,
            'final_imagenet_pred_idx': final_pred_imagenet_idx.item(),
            'attack_success': attack_success,
            'perturbed_image_tensor': perturbed_image.detach().cpu().squeeze(0)  # 移除批次维度
        })

# 最终汇总所有攻击结果
print("\n--- 所有攻击结果汇总 ---")
for res in all_attack_results:
    print(f"图像 {res['image_idx']}, Epsilon {res['epsilon']:.2f}: "
          f"原始类别(CIFAR-10): {res['original_cifar10_label']}, "
          f"原始预测(ImageNet): {res['initial_imagenet_pred_name']} (ID: {res['initial_imagenet_pred_idx']}) -> "
          f"对抗预测(ImageNet): {res['final_imagenet_pred_name']} (ID: {res['final_imagenet_pred_idx']}), "
          f"攻击成功: {res['attack_success']}")

# 可视化所有图像和攻击效果
num_cols = 1 + len(epsilons)
num_rows = num_images_to_test

plt.figure(figsize=(num_cols * 3, num_rows * 3.5))

# 遍历每张原始图像
for r_idx in range(num_rows):
    original_info = original_images_for_plot[r_idx]

    # 绘制原始图像
    plt.subplot(num_rows, num_cols, r_idx * num_cols + 1)
    imshow(unnormalize(original_info['image_tensor']),
           title=f"图像 {r_idx + 1} (原始)\n真值: {original_info['cifar10_label']}\n预测: {original_info['initial_imagenet_pred_name']}\n(ID: {original_info['initial_imagenet_pred_idx']})")

    # 遍历每个epsilon值，绘制对抗样本
    for c_idx, eps in enumerate(epsilons):
        # 找到对应的攻击结果
        # 筛选出当前图像和当前epsilon的结果
        result_for_plot = next(
            (item for item in all_attack_results if item['image_idx'] == r_idx + 1 and item['epsilon'] == eps),
            None
        )

        if result_for_plot:
            plt.subplot(num_rows, num_cols, r_idx * num_cols + (c_idx + 2))  # +2 是因为第一列是原始图像，第二列是epsilon=0的对抗样本
            imshow(unnormalize(result_for_plot['perturbed_image_tensor']),
                   title=f"Epsilon: {eps:.2f}\n预测: {result_for_plot['final_imagenet_pred_name']}\n(ID: {result_for_plot['final_imagenet_pred_idx']})\n成功: {result_for_plot['attack_success']}")
        else:
            plt.subplot(num_rows, num_cols, r_idx * num_cols + (c_idx + 2))
            plt.text(0.5, 0.5, "数据缺失", horizontalalignment='center', verticalalignment='center',
                     transform=plt.gca().transAxes)
            plt.axis('off')

# 调整子图之间的间距，特别是垂直方向的间距
plt.tight_layout(h_pad=3.0)
plt.show()

