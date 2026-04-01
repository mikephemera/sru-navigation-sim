# Copyright (c) 2022-2025, Fan Yang and Per Frivik, ETH Zurich.
# All rights reserved.
#
# SPDX-License-Identifier: MIT

"""Configuration for the Unitree Go2 robot.

The following configuration parameters are available:

* :obj:`GO2_CFG`: The Go2 quadruped robot.

Reference:
    The Go2 is a medium‑sized quadruped robot by Unitree.
"""

import os

import isaaclab.sim as sim_utils
from isaaclab.actuators import ImplicitActuatorCfg
from isaaclab.assets.articulation import ArticulationCfg

# Local assets directory for this extension
_ASSETS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")

__all__ = ["GO2_CFG"]


GO2_CFG = ArticulationCfg(
    spawn=sim_utils.UsdFileCfg(
        usd_path=f"{_ASSETS_DIR}/Robots/Go2/go2.usd",
        activate_contact_sensors=True,
        rigid_props=sim_utils.RigidBodyPropertiesCfg(
            disable_gravity=False,
            retain_accelerations=False,
            linear_damping=0.0,
            angular_damping=0.0,
            max_linear_velocity=None,
            max_angular_velocity=None,
            max_depenetration_velocity=1.0,
            enable_gyroscopic_forces=True,
        ),
        articulation_props=sim_utils.ArticulationRootPropertiesCfg(
            enabled_self_collisions=True, solver_position_iteration_count=4, solver_velocity_iteration_count=0
        ),
    ),
    init_state=ArticulationCfg.InitialStateCfg(
        pos=(0.0, 0.0, 0.6),  # adjust height according to robot size
        joint_pos={
            ".*hip_joint": 0.0,   # all hip joints
            ".*thigh_joint": 0.4, # all thigh joints
            ".*calf_joint": -0.8, # all calf joints
        },
    ),
    actuators={
        "legs": ImplicitActuatorCfg(
            joint_names_expr=[".*hip_joint", ".*thigh_joint", ".*calf_joint"],
            effort_limit_sim=200.0,   # adjust according to robot specs
            velocity_limit_sim=23.0,  # adjust according to robot specs
            stiffness={".*": 100.0},
            damping={".*": 3.5},
        ),
    },
    soft_joint_pos_limit_factor=0.95,
)
"""Configuration of Go2 robot using ImplicitActuatorCfg.

Note:
    The joint regular expressions (.*hip_joint, .*thigh_joint, .*calf_joint) are guesses.
    Please verify the actual joint names in the USD file and update accordingly.
    The effort/velocity limits are placeholder values; replace with the robot's true limits.
"""