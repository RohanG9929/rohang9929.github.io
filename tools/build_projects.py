#!/usr/bin/env python3
"""Generate the eight project pages from structured content.

Content was carried across from the original Bootstrap pages, with typos
corrected and the dead polyfill.io dependency dropped. Output is plain static
HTML committed to the repo — GitHub Pages serves it directly.

    python3 tools/build_projects.py
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent

# ---------------------------------------------------------------- blocks


def h2(t):
    return f'<h2>{t}</h2>'


def h3(t):
    return f'<h3>{t}</h3>'


def p(t):
    return f'<p>{t}</p>'


def eq(latex):
    return f'<div class="eq">\n{latex}\n</div>'


def fig(src, cap='', cls='', plate=None):
    cls = ' '.join(filter(None, [cls, 'fig--plate' if _plate(src, plate) else '']))
    c = f'<figcaption>{cap}</figcaption>' if cap else ''
    return (f'<figure class="fig {cls}">\n'
            f'  <div class="fig__media"><img src="{src}" alt="{_alt(cap)}" '
            f'loading="lazy" decoding="async"></div>\n  {c}\n</figure>')


def figs(srcs, cap='', cols=2, plate=None):
    cls = 'fig--plate' if _plate(srcs[0], plate) else ''
    media = '\n'.join(
        f'    <div class="fig__media"><img src="{s}" alt="" loading="lazy" '
        f'decoding="async"></div>' for s in srcs)
    c = f'<figcaption>{cap}</figcaption>' if cap else ''
    return (f'<figure class="fig {cls}">\n  <div class="fig--row fig--{cols}">\n'
            f'{media}\n  </div>\n  {c}\n</figure>')


# Figures that arrive on a white background (matplotlib plots, CAD renders).
# Measured from the source images, not guessed — see tools/README.
LIGHT_FIGURES = {
    'images/quadrotor.png', 'images/pendulum.png',
    'images/LearningProgress_1.jpg', 'images/LearningProgress_2.jpg',
    'images/Value_1.jpg', 'images/Value_2.jpg',
    'images/Policy_1.jpg', 'images/Policy_2.jpg',
    'images/pose_data1.png', 'images/pose_data4.png',
    'images/vel_data1.png', 'images/vel_data4.png',
    'images/ransac_vel_data1.png', 'images/ransac_vel_data4.png',
    'images/full_gripper.png', 'images/motor.png',
    'images/pulley1.png', 'images/pulley2.png',
    # matplotlib animations — same white ground as the plots
    'images/Control1.mp4', 'images/Control2.mp4',
    'images/flip.mp4', 'images/circular.mp4', 'images/vertical.mp4',
}


def _plate(src, override):
    return override if override is not None else src in LIGHT_FIGURES


def vid(src, cap='', plate=None):
    cls = 'fig--plate' if _plate(src, plate) else ''
    c = f'<figcaption>{cap}</figcaption>' if cap else ''
    return (f'<figure class="fig {cls}">\n  <div class="fig__media">'
            f'<video autoplay loop muted playsinline preload="metadata">'
            f'<source src="{src}" type="video/mp4"></video></div>\n  {c}\n</figure>')


def yt(vid_id, cap=''):
    c = f'<figcaption>{cap}</figcaption>' if cap else ''
    return (f'<figure class="fig">\n  <div class="fig__media" '
            f'style="aspect-ratio:16/9">\n'
            f'    <iframe src="https://www.youtube-nocookie.com/embed/{vid_id}" '
            f'title="{_alt(cap) or "Project video"}" loading="lazy" '
            f'style="width:100%;height:100%;border:0" allowfullscreen '
            f'allow="accelerometer; encrypted-media; gyroscope; picture-in-picture">'
            f'</iframe>\n  </div>\n  {c}\n</figure>')


def _alt(s):
    return s.replace('"', "'").replace('<b>', '').replace('</b>', '')


# ---------------------------------------------------------------- content

DYNAMICS = r"""\begin{equation} \dot{x} = v_x \end{equation}
\begin{equation} m\dot{v_x} = -(u_1 + u_2)\sin \theta \end{equation}
\begin{equation} \dot{y} = v_y \end{equation}
\begin{equation} m\dot{v_y} = (u_1 + u_2)\cos \theta -mg \end{equation}
\begin{equation} \dot{\theta} = \omega \end{equation}
\begin{equation} I\dot{\omega} = r(u_1 + u_2) \end{equation}"""

COST = (r"""\begin{equation} g(x_i, u_i) = (\theta-\pi)^2 + 0.01 \cdot """
        r"""\dot{\theta}_i^2 + 0.0001 \cdot u_i^2 \qquad \textrm{and} """
        r"""\qquad \alpha=0.99 \end{equation}""")

PAGES = {
    # ------------------------------------------------------------------
    'loftr-in-tensorflow': dict(
        math=False,
        tldr='LoFTR extracts high-quality semi-dense matches even in '
             'indistinct regions — low texture, motion blur, repetitive '
             'patterns. We re-implemented it in TensorFlow to widen its reach '
             'beyond the original PyTorch release.',
        body=[
            fig('images/TF_md.png',
                'The LoFTR architecture, re-implemented in TensorFlow.'),
            h2('Abstract'),
            p('This project proposed a re-implementation of the LoFTR '
              'algorithm, the state-of-the-art method for detecting feature '
              'matches between images using deep neural networks. Originally '
              'published in PyTorch, a common research library, this project '
              're-implements the model&rsquo;s complex architecture in '
              'TensorFlow, a framework more commonly used in industry. Time '
              'constraints meant a full training run could not be completed, '
              'but the outcomes show the implementation functions as expected '
              '&mdash; and with a training sample more closely aligned to the '
              'original paper, the results would align more closely too.'),
            h2('Presentation'),
            yt('Gs9Jz6svLko', 'Five-minute project presentation.'),
            h2('Acknowledgements'),
            p('We would like to specially thank the teaching team for Robot '
              'Perception Fall 2022, without whom this project could not have '
              'been completed. We would also like to thank NYU for graciously '
              'allowing us to use the HPC cluster to train our models.'),
        ]),

    # ------------------------------------------------------------------
    'image-stitching': dict(
        math=False,
        tldr='Feature matches between two frames give a homography. The second '
             'frame is warped onto the first, and dynamic weighted fusion '
             'dissolves the seam line that simple pasting leaves behind.',
        body=[
            figs(['images/labLeft.jpg', 'images/labRight.jpg'],
                 'The two source frames, captured side by side.'),
            fig('images/stiched.jpg',
                'The stitched result &mdash; little to no seam line, and the '
                'alignment holds across the overlap.'),
            h2('Pipeline'),
            h3('1 &nbsp;·&nbsp; Grayscale and feature extraction'),
            p('Both images are converted to grayscale so that SIFT can extract '
              'keypoints and descriptors.'),
            figs(['images/left-bw.png', 'images/right-bw.png'],
                 'Grayscale inputs to SIFT.'),
            h3('2 &nbsp;·&nbsp; Matching'),
            p('Descriptors are matched with OpenCV&rsquo;s '
              '<b>FlannBasedMatcher</b>, then filtered with Lowe&rsquo;s ratio '
              'test to keep only confident correspondences.'),
            fig('images/matches.png',
                'Surviving matches after the ratio test.'),
            h3('3 &nbsp;·&nbsp; Homography and warp'),
            p('The retained matches give a homography, which is applied to the '
              'right image to bring it into the left image&rsquo;s frame.'),
            fig('images/homo.png', 'The right frame warped into alignment.'),
            h3('4 &nbsp;·&nbsp; Naive addition, and its seam'),
            p('Laying the left image over the warped right image produces a '
              'sharp vertical seam at the left image&rsquo;s right-hand edge. '
              'It is subtle here, but clearly visible where the arrows point.'),
            fig('images/addition.jpeg',
                'Simple addition. The seam runs vertically through the overlap.'),
            h3('5 &nbsp;·&nbsp; Dynamic weighted fusion'),
            p('Weighted fusion across the overlap removes the seam, blending '
              'the two frames into each other rather than stacking them.'),
            fig('images/seam.png', 'The seam resolved by weighted fusion.'),
            h3('6 &nbsp;·&nbsp; Corner correction'),
            p('Warping leaves ragged corners. A final warp pulls the corners '
              'back to the image edges, giving the finished panorama.'),
            fig('images/output.png', 'Final output.'),
        ]),

    # ------------------------------------------------------------------
    'ilqr': dict(
        math=True,
        tldr='LQR and iLQR controllers flying a 2D quadrotor through '
             'acrobatics. Three controllers were designed: circular tracking, '
             'a vertical hold, and a full 360° flip.',
        body=[
            vid('images/flip.mp4',
                'The quadrotor completing a full flip under iLQR control.'),
            h2('Approach'),
            fig('images/quadrotor.png', 'The 2D quadrotor model.'),
            p('The quadrotor dynamics are defined as:'),
            eq(DYNAMICS),
            p(r'Where \(x\) is the horizontal and \(y\) the vertical position '
              r'of the quadrotor, and \(\theta\) its orientation with respect '
              r'to the horizontal plane. \(v_x\) and \(v_y\) are the linear '
              r'velocities and \(\omega\) the angular velocity. \(u_1\) and '
              r'\(u_2\) are the forces produced by the rotors &mdash; our '
              r'control inputs. \(m\) is the quadrotor mass, \(I\) its moment '
              r'of inertia (a scalar), \(r\) the distance from the centre of '
              r'the frame to the propellers, and \(g\) the gravity constant. '
              r'The full state is \(z = [x, v_x, y, v_y, \theta, \omega]^T\), '
              r'with control \(u = [u_1, u_2]^T\).'),
            h3('Following a circular trajectory'),
            p('A tracking controller, using an LQ design with linear '
              'approximations, follows a circular trajectory.'),
            vid('images/circular.mp4', 'Circular trajectory tracking.'),
            h3('Reaching a vertical orientation'),
            p(r'A controller that brings the robot to a vertical orientation, '
              r'\(\theta = \frac{\pi}{2}\), at \(x = 3,\ y = 3\) and time '
              r'\(t = 5\), starting from the origin. For the remainder of the '
              r'motion it tries to stay close to the origin.'),
            vid('images/vertical.mp4', 'Vertical orientation hold.'),
            h3('Performing a full flip'),
            p(r'A controller that makes the robot perform a full flip, '
              r'reaching the upside-down state \(\theta = \pi\) at '
              r'\(x = 1.5,\ y = 3\) at time \(t = 5\), then \(\theta = 2\pi\) '
              r'at \(x = 3,\ y = 0\) at time \(t = 10\), starting from the '
              r'origin.'),
            vid('images/flip.mp4', 'A full 360° flip under iLQR.'),
            h2('Acknowledgements'),
            p('I would like to specially thank Professor Ludovic Righetti for '
              'allowing me to showcase this project on my website.'),
        ]),

    # ------------------------------------------------------------------
    'q-learning-pendulum': dict(
        math=True,
        tldr='Learning a swing-up policy for an inverted pendulum with no '
             'model of the system. Torque is limited, so the pendulum has to '
             'rock back and forth to build enough energy to invert.',
        body=[
            vid('images/Control1.mp4',
                'The learned policy inverting the pendulum.'),
            p('The Q-learning algorithm took 6000 episodes to learn how to '
              'invert the pendulum. In the video above there is one back-and-'
              'forth swing before the pendulum lifts up and stays inverted.'),
            h2('Approach'),
            fig('images/pendulum.png', 'The pendulum model.'),
            p(r'The inverted pendulum has a limit on the maximum torque it can '
              r'apply, so it must perform a few back-and-forth motions to '
              r'reach the inverted position (\(\theta=\pi\)) from standing '
              r'still (\(\theta=0\)).'),
            p(r'The state is written as \(x = \begin{pmatrix} \theta \\ \omega '
              r'\end{pmatrix}\). The dynamics are time-discretised, with '
              r'\(x_n\) the state at time \(t = n \Delta t\) for a '
              r'discretisation step \(\Delta t\). The following discounted '
              r'cost is minimised, \(\sum_{i=0}^{\infty} \alpha^i g(x_i, '
              r'u_i)\), where:'),
            eq(COST),
            p('This cost mostly penalises deviation from the inverted '
              'position, but also encourages small velocities and small '
              'control effort.'),
            h3(r'Control of \(u \in \{-4,0,4\}\)'),
            vid('images/Control1.mp4',
                r'Learned policy for \(u \in \{-4,0,4\}\).'),
            p('One back-and-forth swing precedes the lift. The graph below '
              'shows cost per episode in blue and average cost in orange, '
              'falling as learning proceeds. This control scheme took 6000 '
              'episodes to converge.'),
            fig('images/LearningProgress_1.jpg',
                'Learning progress &mdash; cost per episode and running mean.'),
            figs(['images/Value_1.jpg', 'images/Policy_1.jpg'],
                 'Value function and policy. The policy is the optimal action '
                 'at each state; the value function is the associated value '
                 'when acting optimally.'),
            h3(r'Control of \(u \in \{-5,0,5\}\)'),
            vid('images/Control2.mp4',
                r'Learned policy for \(u \in \{-5,0,5\}\).'),
            p(r'The extra control effort allows quicker learning in the '
              r'Q-table, visible as a lower final cost of around 200. The '
              r'policy inverts the pendulum faster than the \(u \in '
              r'\{-4,0,4\}\) case &mdash; a single swing, with no back-and-'
              r'forth needed. It again took 6000 episodes, learning slightly '
              r'more in that time.'),
            fig('images/LearningProgress_2.jpg',
                'Learning progress for the higher-torque control.'),
            figs(['images/Value_2.jpg', 'images/Policy_2.jpg'],
                 'Value function and policy for the higher-torque control.'),
            h2('Acknowledgements'),
            p('I would like to specially thank Professor Ludovic Righetti for '
              'allowing me to showcase this project on my website.'),
        ]),

    # ------------------------------------------------------------------
    'vision-pose-estimation': dict(
        math=True,
        tldr='Recovering a drone&rsquo;s pose by decomposing a planar '
             'homography over an April Tag grid, and its velocity from KLT '
             'feature tracks cleaned up with RANSAC.',
        body=[
            h2('Abstract'),
            p('Given a planar distribution of April Tags and corresponding '
              'images captured from the drone, the planar homography matrix is '
              'formulated and decomposed into rotation and translation '
              'vectors, respecting the orthonormality constraints. To estimate '
              'the drone&rsquo;s velocity as it moves between frames, feature '
              'points are extracted and tracked with a <b>KLT</b> tracker, '
              'giving the velocity of the features across frames. The '
              'velocity of the drone then follows from the motion model, with '
              '<b>RANSAC</b> applied for outlier rejection.'),
            h2('Pose from a planar homography'),
            p('The April Tag grid gives a known planar structure. Matching '
              'observed tag corners against that structure yields a homography '
              'per frame, which is decomposed into a rotation and a '
              'translation &mdash; the camera pose &mdash; while enforcing '
              'orthonormality on the rotation.'),
            fig('images/pose_data1.png',
                'Dataset 1 &mdash; estimated position and orientation '
                '(<b>predicted</b> against <b>actual</b>) across all six '
                'degrees of freedom.'),
            fig('images/pose_data4.png',
                'Dataset 4 &mdash; the same six channels on a second sequence.'),
            h2('Velocity from feature tracks'),
            p('Feature points are extracted from each frame and followed with '
              'a KLT tracker. Their apparent motion between frames, combined '
              'with the motion model, gives an estimate of the drone&rsquo;s '
              'linear and angular velocity.'),
            fig('images/vel_data1.png',
                'Dataset 1 &mdash; velocity estimated directly from KLT '
                'feature tracks, before outlier rejection.'),
            fig('images/vel_data4.png',
                'Dataset 4 &mdash; the same, on the second sequence.'),
            h2('RANSAC outlier rejection'),
            p('Tracked features are not uniformly reliable &mdash; features on '
              'moving objects, or badly tracked ones, corrupt the estimate. '
              'RANSAC rejects those outliers before the velocity is computed, '
              'visibly tightening the result.'),
            fig('images/ransac_vel_data1.png',
                'Dataset 1 after RANSAC &mdash; compare against the '
                'unfiltered estimate above.'),
            fig('images/ransac_vel_data4.png',
                'Dataset 4 after RANSAC.'),
        ]),

    # ------------------------------------------------------------------
    'augmented-cube': dict(
        math=False,
        tldr='Calibrate the camera against an Aruco tag grid to obtain the '
             'intrinsics, estimate the camera pose relative to a tag, then '
             'project a 3D cube onto the 2D image plane.',
        body=[
            fig('images/augment-web.gif',
                'A 3D cube projected onto the tag in real time.'),
            h2('Approach'),
            h3('Camera calibration'),
            p('Before the cube could be augmented onto the 2D image plane, the '
              'camera intrinsics were needed. These came from photographing an '
              'Aruco board from multiple angles and running OpenCV&rsquo;s '
              'calibration tools, which return the camera matrix '
              '<b>K</b> and the distortion coefficients.'),
            h3('Obtaining live camera pose'),
            p('While the video runs, the pose of the camera relative to the '
              'image plane is computed using those intrinsics. The four '
              'corners of the Aruco tag define a plane in 3D space; that '
              'plane, together with the camera matrix, gives the 3D rotation '
              'and translation of the camera relative to it &mdash; its pose.'),
            h3('Projecting points'),
            p('With the camera pose known, the tag&rsquo;s corner points can '
              'be projected into 3D. Running the process in reverse, the pose '
              'and the object points are used to define four new object points '
              '&mdash; the remaining corners of the cube.'),
            h3('Drawing the cube'),
            p('The projected points give the 2D image coordinates of the 3D '
              'cube. Drawing lines between them with OpenCV completes the '
              'cube.'),
        ]),

    # ------------------------------------------------------------------
    'line-following': dict(
        math=False,
        tldr='Line-following and path-planning algorithms to navigate a robot '
             'around a track &mdash; first on infrared alone, then with vision '
             'added to distinguish friendlies from enemies.',
        body=[
            fig('images/follow-web.gif', 'The robot following the track.'),
            p('The robot was tasked with making its way around the arena while '
              'avoiding obstacles. With vision added, it had to do the same '
              'while also detecting friendlies and enemies placed around the '
              'arena.'),
            h2('Infrared'),
            p('The robot navigates the arena using only the IR sensor array '
              'and a front-facing ultrasonic sensor. A <b>Propeller '
              'P2X8C4M64P</b> was used here &mdash; a multicore chip running '
              'the line-following algorithm alongside the peripherals: the '
              'mini LCD, the ultrasonic sensor and the LEDs.'),
            yt('A20tuHHq5s0', 'Infrared-only navigation.'),
            h2('Infrared and vision'),
            p('With vision, the robot navigates using the IR array and '
              'ultrasonic sensor while a camera detects friendly and enemy '
              'blocks around the arena. A <b>Raspberry Pi</b> was added '
              'alongside the Propeller: the Propeller kept the line-following '
              'algorithm, and the Pi handled the camera and block detection.'),
            yt('v_PczUwwVuc', 'Navigation with vision added.'),
        ]),

    # ------------------------------------------------------------------
    'dexterous-manipulator': dict(
        math=False,
        tldr='A compliant, under-actuated gripper that adapts to what it '
             'grasps. Lightweight, rapid-prototyped, and forgiving of '
             'uncertainty in object shape and position.',
        body=[
            yt('8YgNTh4wjoE',
               'The final gripper design demonstrating its grasping range.'),
            h2('Development'),
            p('Development of the gripper consisted of four main parts.'),
            h3('Gripper design'),
            fig('images/full_gripper.png', 'The full gripper assembly.'),
            p('The gripper has three joints per finger, each finger consisting '
              'of three sections that pivot around those joints to grip the '
              'object. The fingertip is slightly smaller than the other '
              'joints, and the fingernail is small but protrudes enough to '
              'pick up low-profile objects. The complete design consists of '
              'two grippers, a base, and room for the motor and tendon '
              'routing. Moulding compound is poured into the mould areas atop '
              'each finger, allowing the gripper to grasp with compliance.'),
            h3('Motor selection and tendon routing'),
            p('An <b>XM430</b> motor was selected, chosen for its enclosure '
              'design and minimal mass. The enclosure comes with holes '
              'pre-threaded on the sides, so the motor attaches to the gripper '
              'base by screwing straight through the base into the motor. That '
              'keeps the design simple and light, with no extra mounting '
              'material or housings.'),
            fig('images/motor.png', 'Motor mounted directly to the base.'),
            p('A rope tendon was chosen. Nylon would also work, but stretches '
              'when the motor applies larger torques; rope provided strength '
              'and manoeuvrability. To attach the tendons to the motor, a '
              'pulley was designed that mounts to the motor with the tendons '
              'routed through holes at its edge.'),
            figs(['images/pulley1.png', 'images/pulley2.png'],
                 'Initial pulley design (left) and the revision (right).'),
            p('The initial design broke constantly under larger loads and '
              'transmitted force poorly, so a second was developed. The '
              'revision uses a smaller wrap diameter with a filleted edge, '
              'which strengthened it considerably. The small holes fix the '
              'pulley to the motor; the large one takes the tendon knot.'),
            h3('Passive extension'),
            p('The tendons and motor provide active flexion, but a passive '
              'extension mechanism is also needed. Passive extension aids '
              'grasping, prevents out-of-plane motion of the finger, and '
              'reduces the number of actuators required.'),
            p('Many grippers use springs between sections for this. Aiming for '
              'a lightweight design, we used elastic bands between the gripper '
              'sections instead &mdash; versatile and robust, since bands can '
              'be added for stiffer extension or removed for a more elastic '
              'one, all while staying light.'),
            fig('images/passive_ext.png', 'Elastic bands providing passive '
                'extension between sections.'),
            h3('Gripper pads'),
            p('After printing, Vitaflex-20 was poured into the mould areas, '
              'giving the gripper a soft gripping surface &mdash; the red '
              'section in the image &mdash; and making the design '
              'semi-compliant. A <b>Hybrid Deposition Manufacturing</b> '
              'approach was used, so once moulding was complete the sacrificial '
              'sections of the print could simply be removed and discarded.'),
            fig('images/build.png', 'The moulded gripper, mid-build.'),
            h3('Experimental findings'),
            p('The fingers turned out too large. Gripping big objects such as '
              'a 1.5&nbsp;L bottle, the fingers could not wrap far enough '
              'around; the size also hindered force transmission badly and '
              'made pinch grips with the fingertips nearly impossible.'),
            p('The middle section of each finger was therefore removed, '
              'leaving a two-joint design. This greatly improved both force '
              'transmission and geometric grasping.'),
            fig('images/update.png', 'The revised two-joint gripper.'),
            h2('Acknowledgements'),
            p('I would like to specially thank my Biomechatronics 2020 '
              'professor, Minas Liarokapis, without whom this project could '
              'not have been completed. I would also like to thank Yale '
              'University, whose work and previous designs in dexterous '
              'grippers were of great use.'),
        ]),
}

MATHJAX = """<script>
  window.MathJax = { tex: { tags: 'ams' }, svg: { fontCache: 'global' } };
</script>
<script id="MathJax-script" async
  src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js"></script>"""

TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} — Rohan Gangakhedkar</title>
<meta name="description" content="{desc}">
<meta property="og:type" content="article">
<meta property="og:title" content="{title} — Rohan Gangakhedkar">
<meta property="og:description" content="{desc}">
<link rel="icon" href="../assets/img/favicon.svg" type="image/svg+xml">
<link rel="alternate icon" href="../assets/img/favicon.ico" sizes="any">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;600;700&family=Instrument+Serif:ital@0;1&family=JetBrains+Mono:wght@400;500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../assets/css/site.css">
{mathjax}
</head>
<body>

<header class="head">
  <div class="head__in">
    <a class="head__name" href="../">Rohan Gangakhedkar<span>.</span></a>
    <nav class="head__nav">
      <a href="../#work">Work</a>
      <a href="../projects/">Projects</a>
      <a href="../#about" class="is-hide-xs">About</a>
      <a href="../resume/" class="is-cta">Résumé</a>
    </nav>
  </div>
</header>

<main>

<section class="pcover">
  <div class="shell">
    <a class="pcover__back" href="../projects/">← All projects</a>
    <h1 class="display pcover__title">{title}</h1>
    <p class="pcover__course">{course}</p>
    <p class="pcover__authors">{authors}</p>
    <div class="pcover__cta">{cta}</div>
  </div>
</section>

<div class="shell">
  <article class="pbody">
    <div class="tldr">
      <span>TL;DR</span>
      <p>{tldr}</p>
    </div>
{body}
    <nav class="pnav">
      <a href="{prev_href}">← {prev_title}</a>
      <a href="{next_href}">{next_title} →</a>
    </nav>
  </article>
</div>

</main>

<footer class="foot">
  <div class="shell foot__in">
    <div class="foot__cta">
      <p class="kicker kicker--muted">Get in touch</p>
      <p class="display" style="margin-top:14px">Always happy to talk <em>optics, vision<br>and hard measurements.</em></p>
      <div class="foot__links">
        <a href="mailto:rohang9929@gmail.com">Email</a>
        <a href="https://www.linkedin.com/in/rohan-gangakhedkar/" target="_blank" rel="noopener">LinkedIn</a>
        <a href="https://github.com/RohanG9929" target="_blank" rel="noopener">GitHub</a>
        <a href="../resume/">Résumé</a>
      </div>
    </div>
    <div class="foot__meta">
      Auckland → New York → Boston<br>
      © <span id="yr">2026</span> Rohan Gangakhedkar
    </div>
  </div>
</footer>

<script src="../assets/js/site.js"></script>
</body>
</html>
"""


def authors_html(proj):
    me = 'Rohan Gangakhedkar'
    people = proj.get('people') or []
    if not people:
        return f'{me} &nbsp;·&nbsp; <em>{proj["org"]}</em>'
    names = [me] + [
        (f'<a href="{url}" target="_blank" rel="noopener">{name}</a>'
         if url else name)
        for name, url in people
    ]
    return (', '.join(names) +
            f' &nbsp;·&nbsp; <em>{proj["org"]}</em>')


def main():
    projects = json.loads((ROOT / 'assets/data/projects.json').read_text())
    order = [p['slug'] for p in projects]
    by_slug = {p['slug']: p for p in projects}

    for i, slug in enumerate(order):
        proj = by_slug[slug]
        page = PAGES[slug]

        cta = []
        if proj.get('code'):
            cta.append(f'<a class="btn btn--solid" href="{proj["code"]}" '
                       f'target="_blank" rel="noopener">{proj["code_label"]}</a>')
        cta.append('<a class="btn" href="../projects/">All projects</a>')

        prev_slug = order[i - 1]
        next_slug = order[(i + 1) % len(order)]

        html = TEMPLATE.format(
            title=proj['full'],
            desc=page['tldr'].replace('&rsquo;', "'").replace('&mdash;', '—'),
            mathjax=MATHJAX if page['math'] else '',
            course=proj.get('course') or proj['org'],
            authors=authors_html(proj),
            cta='\n      '.join(cta),
            tldr=page['tldr'],
            body='\n'.join('    ' + b.replace('\n', '\n    ')
                           for b in page['body']),
            prev_href=f'../{prev_slug}/',
            prev_title=by_slug[prev_slug]['title'],
            next_href=f'../{next_slug}/',
            next_title=by_slug[next_slug]['title'],
        )

        out = ROOT / slug / 'index.html'
        out.write_text(html, encoding='utf-8')
        print(f'  wrote {out.relative_to(ROOT)}  ({len(html) // 1024} KB)')

    print(f'\n{len(order)} project pages generated.')


if __name__ == '__main__':
    main()
