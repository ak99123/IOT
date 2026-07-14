import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, ExecuteProcess, TimerAction, SetEnvironmentVariable
from launch.substitutions import LaunchConfiguration, PythonExpression
from launch.conditions import IfCondition
from launch_ros.actions import Node


def generate_launch_description():
    scenario = LaunchConfiguration('scenario')
    gui = LaunchConfiguration('gui')

    turtlebot3_gazebo_pkg = get_package_share_directory('turtlebot3_gazebo')
    tb3_model_file = os.path.join(
        turtlebot3_gazebo_pkg,
        'models',
        'turtlebot3_burger',
        'model.sdf'
    )

    # Use a plain Gazebo world. We start gzserver and gzclient ourselves.
    # This avoids gazebo_ros/launch/gazebo.launch.py adding:
    #   --gui-client-plugin=libgazebo_ros_eol_gui.so
    # which crashes in many Docker/WSL2 setups.
    world_file = '/usr/share/gazebo-11/worlds/empty.world'

    return LaunchDescription([
        SetEnvironmentVariable('TURTLEBOT3_MODEL', 'burger'),
        SetEnvironmentVariable('LIBGL_ALWAYS_SOFTWARE', '1'),
        SetEnvironmentVariable('SVGA_VGPU10', '0'),

        DeclareLaunchArgument('scenario', default_value='mixed'),
        DeclareLaunchArgument('gui', default_value='true'),

        # Start Gazebo server with ROS factory plugin.
        # libgazebo_ros_factory.so is needed so spawn_entity.py can insert TurtleBot3.
        ExecuteProcess(
            cmd=[
                'gzserver',
                '--verbose',
                world_file,
                '-s', 'libgazebo_ros_init.so',
                '-s', 'libgazebo_ros_factory.so',
            ],
            output='screen'
        ),

        # Start Gazebo client WITHOUT libgazebo_ros_eol_gui.so.
        ExecuteProcess(
            condition=IfCondition(gui),
            cmd=['gzclient', '--verbose'],
            output='screen'
        ),

        # Spawn TurtleBot3 after Gazebo server is ready.
        TimerAction(
            period=4.0,
            actions=[
                Node(
                    package='gazebo_ros',
                    executable='spawn_entity.py',
                    arguments=[
                        '-entity', 'turtlebot3_burger',
                        '-file', tb3_model_file,
                        '-x', '0.0',
                        '-y', '0.0',
                        '-z', '0.01',
                    ],
                    output='screen'
                )
            ]
        ),

        # Start temporal validation system.
        TimerAction(
            period=6.0,
            actions=[
                Node(
                    package='xair_execution_layer',
                    executable='execution_layer',
                    name='execution_layer',
                    output='screen'
                ),
                Node(
                    package='xair_execution_layer',
                    executable='gazebo_robot_controller',
                    name='gazebo_robot_controller',
                    output='screen'
                ),
            ]
        ),

        # Start AI simulator.
        TimerAction(
            period=8.0,
            actions=[
                Node(
                    package='xair_execution_layer',
                    executable='ai_simulator',
                    name='ai_simulator',
                    output='screen',
                    parameters=[{
                        'scenario': scenario,
                        'validity_window_ms': 500.0,
                        'publish_period_sec': 1.0,
                    }]
                )
            ]
        ),
    ])
