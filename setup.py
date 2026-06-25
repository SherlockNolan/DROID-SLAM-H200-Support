from setuptools import find_packages, setup
from torch.utils.cpp_extension import BuildExtension, CUDAExtension

import os.path as osp
import torch.utils.cpp_extension as cpp_extension

ROOT = osp.dirname(osp.abspath(__file__))

# Allow building against the locally available CUDA toolkit even when its
# version string does not exactly match the PyTorch wheel metadata.
cpp_extension._check_cuda_version = lambda *args, **kwargs: None

# Keep the arch list compact and aligned with the H200-oriented setup used in HaWoR.
cuda_compile_args = [
    "-gencode=arch=compute_90,code=sm_90",
]

setup(
    name="droid_slam",
    version="0.3",
    packages=find_packages(),
    ext_modules=[
        CUDAExtension(
            "droid_backends",
            include_dirs=[osp.join(ROOT, "thirdparty/eigen")],
            sources=[
                "src/droid.cpp",
                "src/droid_kernels.cu",
                "src/correlation_kernels.cu",
                "src/altcorr_kernel.cu",
            ],
            extra_compile_args={
                "cxx": ["-O2"],
                "nvcc": ["-O2"] + cuda_compile_args,
            },
        ),
        CUDAExtension(
            "lietorch_backends",
            include_dirs=[
                osp.join(ROOT, "thirdparty/lietorch/lietorch/include"),
                osp.join(ROOT, "thirdparty/eigen"),
            ],
            sources=[
                "thirdparty/lietorch/lietorch/src/lietorch.cpp",
                "thirdparty/lietorch/lietorch/src/lietorch_gpu.cu",
                "thirdparty/lietorch/lietorch/src/lietorch_cpu.cpp",
            ],
            extra_compile_args={
                "cxx": ["-O2"],
                "nvcc": ["-O2"] + cuda_compile_args,
            },
        ),
        CUDAExtension(
            "lietorch_extras",
            sources=[
                "thirdparty/lietorch/lietorch/extras/altcorr_kernel.cu",
                "thirdparty/lietorch/lietorch/extras/corr_index_kernel.cu",
                "thirdparty/lietorch/lietorch/extras/se3_builder.cu",
                "thirdparty/lietorch/lietorch/extras/se3_inplace_builder.cu",
                "thirdparty/lietorch/lietorch/extras/se3_solver.cu",
                "thirdparty/lietorch/lietorch/extras/extras.cpp",
            ],
            extra_compile_args={
                "cxx": ["-O2"],
                "nvcc": ["-O2"] + cuda_compile_args,
            },
        ),
    ],
    cmdclass={"build_ext": BuildExtension},
)
