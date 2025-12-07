import type {SidebarsConfig} from '@docusaurus/plugin-content-docs';

// This runs in Node.js - Don't use client-side code here (browser APIs, JSX...)

/**
 * Creating a sidebar enables you to:
 - create an ordered group of docs
 - render a sidebar for each doc of that group
 - provide next/previous navigation

 The sidebars can be generated from the filesystem, or explicitly defined here.

 Create as many sidebars as you want.
 */
const sidebars: SidebarsConfig = {
  // By default, Docusaurus generates a sidebar from the docs folder structure
  tutorialSidebar: [
    'intro', // Default Docusaurus intro
    {
      type: 'category',
      label: 'Introduction to Physical AI & Embodied Intelligence',
      items: ['introduction'],
    },
    {
      type: 'category',
      label: 'Lab Architecture & Hardware Planning',
      items: [
        'lab-architecture/index',
        'lab-architecture/cloud_vs_onprem',
        'lab-architecture/hardware_planning',
      ],
    },
    {
      type: 'category',
      label: 'Module 1: ROS 2 — The Robotic Nervous System',
      items: [
        'ros2/index',
        'ros2/basics',
        'ros2/custom_messages',
        'ros2/setup',
      ],
    },
    {
      type: 'category',
      label: 'Module 2: Digital Twin — Gazebo & Unity',
      items: [
        'digital-twin/index',
        'digital-twin/introduction',
        'digital-twin/humanoid_models',
        'digital-twin/ros2_integration',
        'digital-twin/setup-sims',
      ],
    },
    {
      type: 'category',
      label: 'Module 3: AI Brain — NVIDIA Isaac & Jetson',
      items: [
        'ai-brain/index',
        'ai-brain/jetson_intro',
        'ai-brain/jetson_perception',
      ],
    },
    {
      type: 'category',
      label: 'Module 4: Vision-Language-Action (VLA)',
      items: ['vla/index'],
    },
    {
      type: 'category',
      label: 'Conversational Robotics with LLMs',
      items: [
        'conversational-robotics/index',
        'conversational-robotics/whisper',
        'conversational-robotics/llm_planning',
      ],
    },
    {
      type: 'category',
      label: 'Capstone: Autonomous Humanoid System',
      items: [
        'capstone/index',
        'capstone/overview',
        'capstone/vla_integration',
      ],
    },
    'sim-to-real/index',
    'cloud-on-prem/index',
    'troubleshooting/index',
    'validation/index',
  ],

  // But you can create a sidebar manually
  /*
  tutorialSidebar: [
    'intro',
    'hello',
    {
      type: 'category',
      label: 'Tutorial',
      items: ['tutorial-basics/create-a-document'],
    },
  ],
   */
};

export default sidebars;
