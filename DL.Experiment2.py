{
  "nbformat": 4,
  "nbformat_minor": 0,
  "metadata": {
    "colab": {
      "provenance": [],
      "authorship_tag": "ABX9TyPuuG6eUTqCF/RPnCqt4I9S",
      "include_colab_link": true
    },
    "kernelspec": {
      "name": "python3",
      "display_name": "Python 3"
    },
    "language_info": {
      "name": "python"
    }
  },
  "cells": [
    {
      "cell_type": "markdown",
      "metadata": {
        "id": "view-in-github",
        "colab_type": "text"
      },
      "source": [
        "<a href=\"https://colab.research.google.com/github/tanishkaarora26-hue/24BAI10181/blob/main/DL.Experiment2.py\" target=\"_parent\"><img src=\"https://colab.research.google.com/assets/colab-badge.svg\" alt=\"Open In Colab\"/></a>"
      ]
    },
    {
      "cell_type": "code",
      "execution_count": 2,
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/",
          "height": 1000
        },
        "id": "NgH4ptS5OPGV",
        "outputId": "ff7be88b-a76a-40dd-bbf3-ddddaf8b87e3"
      },
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "  label                                               text\n",
            "0   ham  Go until jurong point, crazy.. Available only ...\n",
            "1   ham                      Ok lar... Joking wif u oni...\n",
            "2  spam  Free entry in 2 a wkly comp to win FA Cup fina...\n",
            "3   ham  U dun say so early hor... U c already then say...\n",
            "4   ham  Nah I don't think he goes to usf, he lives aro...\n",
            "label\n",
            "ham     4825\n",
            "spam     747\n",
            "Name: count, dtype: int64\n"
          ]
        },
        {
          "output_type": "display_data",
          "data": {
            "text/plain": [
              "\u001b[1mModel: \"sequential_1\"\u001b[0m\n"
            ],
            "text/html": [
              "<pre style=\"white-space:pre;overflow-x:auto;line-height:normal;font-family:Menlo,'DejaVu Sans Mono',consolas,'Courier New',monospace\"><span style=\"font-weight: bold\">Model: \"sequential_1\"</span>\n",
              "</pre>\n"
            ]
          },
          "metadata": {}
        },
        {
          "output_type": "display_data",
          "data": {
            "text/plain": [
              "┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━┓\n",
              "┃\u001b[1m \u001b[0m\u001b[1mLayer (type)                   \u001b[0m\u001b[1m \u001b[0m┃\u001b[1m \u001b[0m\u001b[1mOutput Shape          \u001b[0m\u001b[1m \u001b[0m┃\u001b[1m \u001b[0m\u001b[1m      Param #\u001b[0m\u001b[1m \u001b[0m┃\n",
              "┡━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━┩\n",
              "│ dense_3 (\u001b[38;5;33mDense\u001b[0m)                 │ (\u001b[38;5;45mNone\u001b[0m, \u001b[38;5;34m64\u001b[0m)             │       \u001b[38;5;34m192,064\u001b[0m │\n",
              "├─────────────────────────────────┼────────────────────────┼───────────────┤\n",
              "│ dropout (\u001b[38;5;33mDropout\u001b[0m)               │ (\u001b[38;5;45mNone\u001b[0m, \u001b[38;5;34m64\u001b[0m)             │             \u001b[38;5;34m0\u001b[0m │\n",
              "├─────────────────────────────────┼────────────────────────┼───────────────┤\n",
              "│ dense_4 (\u001b[38;5;33mDense\u001b[0m)                 │ (\u001b[38;5;45mNone\u001b[0m, \u001b[38;5;34m32\u001b[0m)             │         \u001b[38;5;34m2,080\u001b[0m │\n",
              "├─────────────────────────────────┼────────────────────────┼───────────────┤\n",
              "│ dense_5 (\u001b[38;5;33mDense\u001b[0m)                 │ (\u001b[38;5;45mNone\u001b[0m, \u001b[38;5;34m1\u001b[0m)              │            \u001b[38;5;34m33\u001b[0m │\n",
              "└─────────────────────────────────┴────────────────────────┴───────────────┘\n"
            ],
            "text/html": [
              "<pre style=\"white-space:pre;overflow-x:auto;line-height:normal;font-family:Menlo,'DejaVu Sans Mono',consolas,'Courier New',monospace\">┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━┓\n",
              "┃<span style=\"font-weight: bold\"> Layer (type)                    </span>┃<span style=\"font-weight: bold\"> Output Shape           </span>┃<span style=\"font-weight: bold\">       Param # </span>┃\n",
              "┡━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━┩\n",
              "│ dense_3 (<span style=\"color: #0087ff; text-decoration-color: #0087ff\">Dense</span>)                 │ (<span style=\"color: #00d7ff; text-decoration-color: #00d7ff\">None</span>, <span style=\"color: #00af00; text-decoration-color: #00af00\">64</span>)             │       <span style=\"color: #00af00; text-decoration-color: #00af00\">192,064</span> │\n",
              "├─────────────────────────────────┼────────────────────────┼───────────────┤\n",
              "│ dropout (<span style=\"color: #0087ff; text-decoration-color: #0087ff\">Dropout</span>)               │ (<span style=\"color: #00d7ff; text-decoration-color: #00d7ff\">None</span>, <span style=\"color: #00af00; text-decoration-color: #00af00\">64</span>)             │             <span style=\"color: #00af00; text-decoration-color: #00af00\">0</span> │\n",
              "├─────────────────────────────────┼────────────────────────┼───────────────┤\n",
              "│ dense_4 (<span style=\"color: #0087ff; text-decoration-color: #0087ff\">Dense</span>)                 │ (<span style=\"color: #00d7ff; text-decoration-color: #00d7ff\">None</span>, <span style=\"color: #00af00; text-decoration-color: #00af00\">32</span>)             │         <span style=\"color: #00af00; text-decoration-color: #00af00\">2,080</span> │\n",
              "├─────────────────────────────────┼────────────────────────┼───────────────┤\n",
              "│ dense_5 (<span style=\"color: #0087ff; text-decoration-color: #0087ff\">Dense</span>)                 │ (<span style=\"color: #00d7ff; text-decoration-color: #00d7ff\">None</span>, <span style=\"color: #00af00; text-decoration-color: #00af00\">1</span>)              │            <span style=\"color: #00af00; text-decoration-color: #00af00\">33</span> │\n",
              "└─────────────────────────────────┴────────────────────────┴───────────────┘\n",
              "</pre>\n"
            ]
          },
          "metadata": {}
        },
        {
          "output_type": "display_data",
          "data": {
            "text/plain": [
              "\u001b[1m Total params: \u001b[0m\u001b[38;5;34m194,177\u001b[0m (758.50 KB)\n"
            ],
            "text/html": [
              "<pre style=\"white-space:pre;overflow-x:auto;line-height:normal;font-family:Menlo,'DejaVu Sans Mono',consolas,'Courier New',monospace\"><span style=\"font-weight: bold\"> Total params: </span><span style=\"color: #00af00; text-decoration-color: #00af00\">194,177</span> (758.50 KB)\n",
              "</pre>\n"
            ]
          },
          "metadata": {}
        },
        {
          "output_type": "display_data",
          "data": {
            "text/plain": [
              "\u001b[1m Trainable params: \u001b[0m\u001b[38;5;34m194,177\u001b[0m (758.50 KB)\n"
            ],
            "text/html": [
              "<pre style=\"white-space:pre;overflow-x:auto;line-height:normal;font-family:Menlo,'DejaVu Sans Mono',consolas,'Courier New',monospace\"><span style=\"font-weight: bold\"> Trainable params: </span><span style=\"color: #00af00; text-decoration-color: #00af00\">194,177</span> (758.50 KB)\n",
              "</pre>\n"
            ]
          },
          "metadata": {}
        },
        {
          "output_type": "display_data",
          "data": {
            "text/plain": [
              "\u001b[1m Non-trainable params: \u001b[0m\u001b[38;5;34m0\u001b[0m (0.00 B)\n"
            ],
            "text/html": [
              "<pre style=\"white-space:pre;overflow-x:auto;line-height:normal;font-family:Menlo,'DejaVu Sans Mono',consolas,'Courier New',monospace\"><span style=\"font-weight: bold\"> Non-trainable params: </span><span style=\"color: #00af00; text-decoration-color: #00af00\">0</span> (0.00 B)\n",
              "</pre>\n"
            ]
          },
          "metadata": {}
        },
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "Epoch 1/10\n",
            "\u001b[1m126/126\u001b[0m \u001b[32m━━━━━━━━━━━━━━━━━━━━\u001b[0m\u001b[37m\u001b[0m \u001b[1m7s\u001b[0m 16ms/step - accuracy: 0.8634 - loss: 0.3818 - val_accuracy: 0.8498 - val_loss: 0.2169\n",
            "Epoch 2/10\n",
            "\u001b[1m126/126\u001b[0m \u001b[32m━━━━━━━━━━━━━━━━━━━━\u001b[0m\u001b[37m\u001b[0m \u001b[1m2s\u001b[0m 12ms/step - accuracy: 0.9641 - loss: 0.1046 - val_accuracy: 0.9821 - val_loss: 0.0746\n",
            "Epoch 3/10\n",
            "\u001b[1m126/126\u001b[0m \u001b[32m━━━━━━━━━━━━━━━━━━━━\u001b[0m\u001b[37m\u001b[0m \u001b[1m2s\u001b[0m 10ms/step - accuracy: 0.9890 - loss: 0.0360 - val_accuracy: 0.9888 - val_loss: 0.0552\n",
            "Epoch 4/10\n",
            "\u001b[1m126/126\u001b[0m \u001b[32m━━━━━━━━━━━━━━━━━━━━\u001b[0m\u001b[37m\u001b[0m \u001b[1m2s\u001b[0m 14ms/step - accuracy: 0.9943 - loss: 0.0188 - val_accuracy: 0.9865 - val_loss: 0.0527\n",
            "Epoch 5/10\n",
            "\u001b[1m126/126\u001b[0m \u001b[32m━━━━━━━━━━━━━━━━━━━━\u001b[0m\u001b[37m\u001b[0m \u001b[1m1s\u001b[0m 5ms/step - accuracy: 0.9970 - loss: 0.0106 - val_accuracy: 0.9865 - val_loss: 0.0554\n",
            "Epoch 6/10\n",
            "\u001b[1m126/126\u001b[0m \u001b[32m━━━━━━━━━━━━━━━━━━━━\u001b[0m\u001b[37m\u001b[0m \u001b[1m1s\u001b[0m 8ms/step - accuracy: 0.9988 - loss: 0.0064 - val_accuracy: 0.9888 - val_loss: 0.0542\n",
            "Epoch 7/10\n",
            "\u001b[1m126/126\u001b[0m \u001b[32m━━━━━━━━━━━━━━━━━━━━\u001b[0m\u001b[37m\u001b[0m \u001b[1m1s\u001b[0m 9ms/step - accuracy: 0.9990 - loss: 0.0040 - val_accuracy: 0.9888 - val_loss: 0.0590\n",
            "Epoch 8/10\n",
            "\u001b[1m126/126\u001b[0m \u001b[32m━━━━━━━━━━━━━━━━━━━━\u001b[0m\u001b[37m\u001b[0m \u001b[1m1s\u001b[0m 9ms/step - accuracy: 0.9995 - loss: 0.0027 - val_accuracy: 0.9865 - val_loss: 0.0631\n",
            "Epoch 9/10\n",
            "\u001b[1m126/126\u001b[0m \u001b[32m━━━━━━━━━━━━━━━━━━━━\u001b[0m\u001b[37m\u001b[0m \u001b[1m1s\u001b[0m 9ms/step - accuracy: 0.9998 - loss: 0.0019 - val_accuracy: 0.9888 - val_loss: 0.0654\n",
            "Epoch 10/10\n",
            "\u001b[1m126/126\u001b[0m \u001b[32m━━━━━━━━━━━━━━━━━━━━\u001b[0m\u001b[37m\u001b[0m \u001b[1m1s\u001b[0m 5ms/step - accuracy: 0.9998 - loss: 0.0014 - val_accuracy: 0.9888 - val_loss: 0.0659\n",
            "\u001b[1m35/35\u001b[0m \u001b[32m━━━━━━━━━━━━━━━━━━━━\u001b[0m\u001b[37m\u001b[0m \u001b[1m0s\u001b[0m 3ms/step\n",
            "Confusion matrix:\n",
            " [[959   7]\n",
            " [ 20 129]]\n",
            "Accuracy : 0.9757847533632287\n",
            "Precision: 0.9485294117647058\n",
            "Recall   : 0.8657718120805369\n",
            "              precision    recall  f1-score   support\n",
            "\n",
            "    Non-spam       0.98      0.99      0.99       966\n",
            "        Spam       0.95      0.87      0.91       149\n",
            "\n",
            "    accuracy                           0.98      1115\n",
            "   macro avg       0.96      0.93      0.95      1115\n",
            "weighted avg       0.98      0.98      0.98      1115\n",
            "\n"
          ]
        },
        {
          "output_type": "display_data",
          "data": {
            "text/plain": [
              "<Figure size 640x480 with 2 Axes>"
            ],
            "image/png": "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GY0bNzZGjhxpHDhwwBgxYoSRP39+67UD9yIlJcXw9vY23njjDePGjRu37SPJKFy4sPHRRx8Z+/fvNwYNGmS4uroav/76q7XPiBEjjO+//944evSosWLFCiMwMNAYM2aMdfvQoUMNb29v4+mnnzb27t1rrFixwnBzczMaN25svP7668Zvv/1mfPLJJ4YkY+vWraZfN3CvSDbysFvJhmEYxiOPPGJ07tzZMAzbZOP55583GjVqZLNf//79jbCwMOv7kJAQ44UXXrC+T09PNwICAowpU6bc8dwtWrQwOnXqdNttt5KN0aNHW9tSUlKM4sWL2/yD+09RUVFG27Ztba4vJCTESEtLs7aVK1fOeOyxx6zvU1NTDS8vL2P+/Pl3PC6QFUuWLDEKFixoeHh4GLVr1zaio6ONn376ybpdkvHqq6/a7FOzZk2je/fudzzmO++8Y1SvXt36fujQoUaBAgWMxMREa1vjxo2NkiVLZvh+j42NtcdlAaZiGMVJjBkzRrNmzdK+ffts2vft26eIiAibtoiICB08eFBpaWnWtkqVKlm/tlgsCgoK0pkzZyRJTZo0kbe3t7y9vVWhQgVJUvfu3bVgwQJVqVJFb775prZs2ZIhplq1alm/zpcvn2rUqGET36RJk1S9enUVLVpU3t7emjZtmk6cOGFzjAoVKsjF5f++jQMDAxUeHm597+rqqsKFC1tjBe5V27ZtdfLkSa1YsUJPPvmkvv32W1WrVk0zZ8609vn79/at93//3l64cKEiIiIUFBQkb29vDRo0KMP3dsmSJeXj42N9HxgYqLCwsAzf73xvIzcg2XASderUUePGjRUdHX1X++fPn9/mvcViUXp6uiTp448/1u7du7V792598cUXkm4mIMePH1fv3r118uRJNWjQQP369cv0+RYsWKB+/fqpS5cuWrt2rXbv3q1OnTopOTn5P+P6t1gBe/Dw8FCjRo00ePBgbdmyRR07dtTQoUMztW98fLw6dOigpk2batWqVdq1a5feeustvreRp5FsOJHRo0dr5cqVio+Pt7aVL18+w5K977//Xg888IBcXV0zddz77rtPZcqUUZkyZRQSEmJtL1q0qCIjIzVnzhy9//77GSaVbt261fp1amqqduzYofLly1tjqF27tl577TVVrVpVZcqU0eHDh7N8zUB2CAsL07Vr16zv//69fev9re/tLVu2KCQkRG+99ZZq1KihsmXL6vjx49kaL5Dd8jk6AGSf8PBwdejQQePHj7e29e3bVw899JBGjBihdu3aKT4+XhMnTtTkyZPv6VxDhgxR9erVVaFCBSUlJWnVqlXWf2xvmTRpksqWLavy5ctr3Lhxunjxojp37ixJKlu2rD799FN99dVXCg0N1ezZs7V9+3aFhobeU1zAvTh//ryeeeYZde7cWZUqVZKPj49+/PFHxcXFqVWrVtZ+ixcvVo0aNfToo49q7ty5+uGHHzR9+nRJN7+3T5w4oQULFuihhx7S6tWrtWzZMkddEpAtqGw4mZiYGJuya7Vq1bRo0SItWLBAFStW1JAhQxQTE6OOHTve03nc3NwUHR2tSpUqqU6dOnJ1ddWCBQts+owePVqjR49W5cqVtXnzZq1YsUJFihSRJL3yyitq06aN2rVrp5o1a+r8+fN67bXX7ikm4F55e3urZs2aGjdunOrUqaOKFStq8ODBevnllzVx4kRrv+HDh2vBggWqVKmSPv30U82fP19hYWGSpJYtW6p3797q0aOHqlSpoi1btmjw4MGOuiQgW/CIeWS7Y8eOKTQ0VLt27VKVKlUcHQ5gVxaLRcuWLVPr1q0dHQqQY1DZAAAApiLZAAAApmIYBQAAmIrKBgAAMBXJBgAAMBXJBgAAMBXJBgAAMBXJBpAHdezY0eY+D/Xq1dMbb7yR7XF8++23slgsunTpUrafG0DOQbIBZKOOHTvKYrHIYrHIzc1NZcqUUUxMjFJTU00972effaYRI0Zkqi8JAgB749koQDZ78sknNWPGDCUlJemLL75QVFSU8ufPn+GJvMnJyXJzc7PLOQsVKmSX4wDA3aCyAWQzd3d3BQUFKSQkRN27d1fDhg21YsUK69DHyJEjFRwcrHLlykmSfv/9dz377LPy9/dXoUKF1KpVKx07dsx6vLS0NPXp00f+/v4qXLiw3nzzTf3z9jn/HEZJSkrSgAEDdP/998vd3V1lypTR9OnTdezYMdWvX1+SVLBgQVksFutzctLT0xUbG6vQ0FB5enqqcuXKWrJkic15vvjiCz3wwAPy9PRU/fr1beIE4LxINgAH8/T0VHJysiRp/fr12r9/v9atW6dVq1YpJSVFjRs3lo+Pj7777jt9//338vb21pNPPmnd57333tPMmTP1ySefaPPmzbpw4cJ/PkX0pZde0vz58zV+/Hjt27dPH374oby9vXX//fdr6dKlkqT9+/fr1KlT+uCDDyRJsbGx+vTTTzV16lTt3btXvXv31gsvvKCNGzdKupkUtWnTRi1atNDu3bvVtWtXDRw40KyPDUBuYgDINpGRkUarVq0MwzCM9PR0Y926dYa7u7vRr18/IzIy0ggMDDSSkpKs/WfPnm2UK1fOSE9Pt7YlJSUZnp6exldffWUYhmEUK1bMiIuLs25PSUkxihcvbj2PYRhG3bp1jV69ehmGYRj79+83JBnr1q27bYzffPONIcm4ePGite3GjRtGgQIFjC1bttj07dKli/Hcc88ZhmEY0dHRRlhYmM32AQMGZDgWAOfDnA0gm61atUre3t5KSUlRenq6nn/+eQ0bNkxRUVEKDw+3mafx008/6dChQ/Lx8bE5xo0bN3T48GFdvnxZp06dUs2aNa3b8uXLpxo1amQYSrll9+7dcnV1Vd26dTMd86FDh3T9+nU1atTIpj05OVlVq1aVJO3bt88mDkmqVatWps8BIO8i2QCyWf369TVlyhS5ubkpODhY+fL934+hl5eXTd+rV6+qevXqmjt3bobjFC1a9K7O7+npmeV9rl69KklavXq17rvvPptt7u7udxUHAOdBsgFkMy8vL5UpUyZTfatVq6aFCxcqICBAvr6+t+1TrFgxbdu2TXXq1JEkpaamaseOHapWrdpt+4eHhys9PV0bN25Uw4YNM2y/VVlJS0uztoWFhcnd3V0nTpy4Y0WkfPnyWrFihU3b1q1b//siAeR5TBAFcrAOHTqoSJEiatWqlb777jsdPXpU3377rXr27Kk//vhDktSrVy+NHj1ay5cv12+//abXXnvtX++RUbJkSUVGRqpz585avny59ZiLFi2SJIWEhMhisWjVqlU6e/asrl69Kh8fH/Xr10+9e/fWrFmzdPjwYe3cuVMTJkzQrFmzJEmvvvqqDh48qP79+2v//v2aN2+eZs6cafZHBCAXINkAcrACBQpo06ZNKlGihNq0aaPy5curS5cuunHjhrXS0bdvX7344ouKjIxUrVq15OPjo6eeeupfjztlyhQ9/fTTeu211/Tggw/q5Zdf1rVr1yRJ9913n4YPH66BAwcqMDBQPXr0kCSNGDFCgwcPVmxsrMqXL68nn3xSq1evVmhoqCSpRIkSWrp0qZYvX67KlStr6tSpGjVqlImfDoDcwmLcaRYZAACAHVDZAAAApiLZAAAApiLZAAAApiLZAAAApiLZAAAApiLZAAAApiLZAAAApiLZAAAApiLZAAAApiLZAAAApiLZAAAApiLZAAAApvp/h0cgwFmIw/8AAAAASUVORK5CYII=\n"
          },
          "metadata": {}
        },
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "('SPAM', 0.9998399615287781)\n",
            "('NOT SPAM', 4.157766966272902e-07)\n"
          ]
        }
      ],
      "source": [
        "import io, re, zipfile, urllib.request\n",
        "import numpy as np\n",
        "import pandas as pd\n",
        "import matplotlib.pyplot as plt\n",
        "import seaborn as sns\n",
        "from sklearn.model_selection import train_test_split\n",
        "from sklearn.feature_extraction.text import TfidfVectorizer\n",
        "from sklearn.metrics import (confusion_matrix, precision_score,\n",
        "                             recall_score, accuracy_score, classification_report)\n",
        "from tensorflow import keras\n",
        "from tensorflow.keras import layers\n",
        "\n",
        "# 1. Load the SMS Spam Collection dataset (UCI repository)\n",
        "url = \"https://archive.ics.uci.edu/ml/machine-learning-databases/00228/smsspamcollection.zip\"\n",
        "raw = urllib.request.urlopen(url).read()\n",
        "with zipfile.ZipFile(io.BytesIO(raw)) as z:\n",
        "    with z.open(\"SMSSpamCollection\") as f:\n",
        "        df = pd.read_csv(f, sep=\"\\t\", header=None, names=[\"label\", \"text\"])\n",
        "# (If the download fails, upload SMSSpamCollection to Colab and use\n",
        "#  pd.read_csv(\"SMSSpamCollection\", sep=\"\\t\", header=None, names=[\"label\",\"text\"]))\n",
        "\n",
        "print(df.head())\n",
        "print(df[\"label\"].value_counts())\n",
        "\n",
        "# 2. Pre-processing: lowercase, remove punctuation/digits, encode labels\n",
        "df[\"text\"] = (df[\"text\"].str.lower()\n",
        "                         .str.replace(r\"[^a-z\\s]\", \" \", regex=True)\n",
        "                         .str.replace(r\"\\s+\", \" \", regex=True).str.strip())\n",
        "df[\"y\"] = (df[\"label\"] == \"spam\").astype(int)      # spam = 1, ham = 0\n",
        "\n",
        "# 3. Feature extraction: TF-IDF\n",
        "tfidf = TfidfVectorizer(max_features=3000, stop_words=\"english\")\n",
        "X = tfidf.fit_transform(df[\"text\"]).toarray()\n",
        "y = df[\"y\"].values\n",
        "\n",
        "X_train, X_test, y_train, y_test = train_test_split(\n",
        "    X, y, test_size=0.2, random_state=42, stratify=y)\n",
        "\n",
        "# 4. ANN with sigmoid output\n",
        "model = keras.Sequential([\n",
        "    layers.Input(shape=(X_train.shape[1],)),\n",
        "    layers.Dense(64, activation=\"relu\"),\n",
        "    layers.Dropout(0.3),\n",
        "    layers.Dense(32, activation=\"relu\"),\n",
        "    layers.Dense(1, activation=\"sigmoid\")          # binary output\n",
        "])\n",
        "model.compile(optimizer=\"adam\", loss=\"binary_crossentropy\", metrics=[\"accuracy\"])\n",
        "model.summary()\n",
        "\n",
        "history = model.fit(X_train, y_train, epochs=10, batch_size=32,\n",
        "                    validation_split=0.1, verbose=1)\n",
        "\n",
        "# 5. Evaluation\n",
        "y_prob = model.predict(X_test)\n",
        "y_pred = (y_prob > 0.5).astype(int).ravel()\n",
        "\n",
        "cm = confusion_matrix(y_test, y_pred)\n",
        "print(\"Confusion matrix:\\n\", cm)\n",
        "print(\"Accuracy :\", accuracy_score(y_test, y_pred))\n",
        "print(\"Precision:\", precision_score(y_test, y_pred))\n",
        "print(\"Recall   :\", recall_score(y_test, y_pred))\n",
        "print(classification_report(y_test, y_pred, target_names=[\"Non-spam\", \"Spam\"]))\n",
        "\n",
        "sns.heatmap(cm, annot=True, fmt=\"d\", cmap=\"Blues\",\n",
        "            xticklabels=[\"Non-spam\", \"Spam\"], yticklabels=[\"Non-spam\", \"Spam\"])\n",
        "plt.xlabel(\"Predicted\"); plt.ylabel(\"Actual\"); plt.title(\"Confusion Matrix\")\n",
        "plt.show()\n",
        "\n",
        "# 6. Predict new messages\n",
        "def predict_message(msg):\n",
        "    msg = re.sub(r\"[^a-z\\s]\", \" \", msg.lower())      # same cleaning as training\n",
        "    msg = re.sub(r\"\\s+\", \" \", msg).strip()\n",
        "    msg = tfidf.transform([msg]).toarray()\n",
        "    prob = model.predict(msg, verbose=0)[0][0]\n",
        "    return \"SPAM\" if prob > 0.5 else \"NOT SPAM\", float(prob)\n",
        "\n",
        "print(predict_message(\"Congratulations! You won a free prize. Call now to claim\"))\n",
        "print(predict_message(\"Hey, are we meeting for lunch tomorrow?\"))\n"
      ]
    }
  ]
}