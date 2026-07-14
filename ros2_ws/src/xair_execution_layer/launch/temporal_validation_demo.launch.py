from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, TimerAction
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    scenario = LaunchConfiguration('scenario')

    return LaunchDescription([
        DeclareLaunchArgument('scenario', default_value='mixed'),

        Node(
            package='xair_execution_layer',
            executable='execution_layer',
            name='execution_layer',
            output='screen'
        ),

        Node(
            package='xair_execution_layer',
            executable='robot_controller',
            name='robot_controller',
            output='screen'
        ),

        TimerAction(
            period=1.0,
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
