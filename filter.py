# import cv2
# import numpy as np
# import matplotlib.pyplot as plt
# from scipy.interpolate import interp1d

# def plot_red25_spectral():
#     wavelengths = np.linspace(400, 700, 300)
    
#     # I approximated the Red 25 spectral response on Desmos
#     # Plot digitizers felt like a pain to use online 
#     transmittance = 40 * np.tanh((0.15 * wavelengths) - 88) + 40
#     transmittance /= 100.0 # Normalize

#     return wavelengths, transmittance

# def get_filter_matrix():
#     cmf_data = np.loadtxt("cie1931_2deg.csv", delimiter=',')    # CIE-1931 2-deg wavelength vs. XYZ curve CMFs
#     d65_data = np.loadtxt("cie_d65.csv", delimiter=',')         # Standard illuminant D65 (CIE) [Standard daylight]
    
#     wavelengths, taus = plot_red25_spectral()

#     # Interpolate CMFs
#     interp_x = interp1d(cmf_data[:, 0], cmf_data[:, 1], bounds_error=False, fill_value=0)
#     interp_y = interp1d(cmf_data[:, 0], cmf_data[:, 2], bounds_error=False, fill_value=0)
#     interp_z = interp1d(cmf_data[:, 0], cmf_data[:, 3], bounds_error=False, fill_value=0)
#     interp_d65 = interp1d(d65_data[:, 0], d65_data[:, 1], bounds_error=False, fill_value=0)
    
#     cmf_x = interp_x(wavelengths)
#     cmf_y = interp_y(wavelengths)
#     cmf_z = interp_z(wavelengths)
#     illum_d65 = interp_d65(wavelengths)

#     # Calculate XYZ colour of illuminant through Red 25 filter
#     X = np.sum(illum_d65 * taus * cmf_x)
#     Y = np.sum(illum_d65 * taus * cmf_y)
#     Z = np.sum(illum_d65 * taus * cmf_z)

#     white = np.sum(illum_d65 * cmf_y)
#     xyz_filter_color = np.array([X, Y, Z]) / white # Normalize by whitepoint

#     # https://stackoverflow.com/questions/66360637/which-matrix-is-correct-to-map-xyz-to-linear-rgb-for-srgb
#     XYZ_TO_sRGB = np.array([
#         [ 3.2406, -1.5372, -0.4986],
#         [-0.9689,  1.8758,  0.0415],
#         [ 0.0557, -0.2040,  1.0570]
#     ])

#     rgb_filter_color = XYZ_TO_sRGB @ xyz_filter_color

#     # Luminance weights for sRGB
#     # https://ninedegreesbelow.com/photography/srgb-luminance.html
#     Y_r = 0.2126
#     Y_g = 0.7152
#     Y_b = 0.0722

#     R_tint, G_tint, B_tint = np.clip(rgb_filter_color, 0, 1)

#     filter_matrix = np.array([
#         [Y_b * B_tint, Y_g * B_tint, Y_r * B_tint],  # B_new
#         [Y_b * G_tint, Y_g * G_tint, Y_r * G_tint],  # G_new
#         [Y_b * R_tint, Y_g * R_tint, Y_r * R_tint]   # R_new
#     ], dtype=np.float32)

#     return filter_matrix

# def apply_red_filter(img, mat):
#     """Pass a 3x3 colour transformation matrix that simulates the filter"""
#     return cv2.transform(img, mat)

# lambdas, taus = plot_red25_spectral()

# red_matrix = np.array([
#     [0, 0, 0],
#     [0.01, 0.01, 0.01],
#     [0.05, 0.01, 0.9]
# ])

# red_matrix_2 = get_filter_matrix()

# print(red_matrix_2)

# img = cv2.imread("bliss.png")
# b,g,r = cv2.split(img)
# img_crude = cv2.merge([b*0.1, g*0.1, r*1.0])
# img_red = apply_red_filter(img, red_matrix)
# img_red2 = apply_red_filter(img, red_matrix_2)
# cv2.imshow("Crude Red Filter", img_crude)
# cv2.imshow("Ideal Red Filter", img_red)
# cv2.imshow("Calculated Red Filter", img_red2)
# cv2.waitKey(0)
# cv2.destroyAllWindows()
import cv2
import numpy as np

img = cv2.imread("bliss.png")

red_matrix = np.array([
    [0, 0, 0],
    [0.01, 0.01, 0.01],
    [0.05, 0.01, 0.9]
])
img_filtered = cv2.transform(img, red_matrix)

cv2.imshow("Crude red filter", img_filtered)
cv2.waitKey(0)
cv2.destroyAllWindows()