#
# Title: Graph Utility Functions
# Author: Tom Rowan, ST20285213
#

# Pandas and numpy
import pandas as pd
import numpy as np

# Matplot Lib
import matplotlib.pyplot as plt
from matplotlib.pyplot import figure
import matplotlib.colors as mcolors

# Seaborn Graphs
import seaborn as sns

# Internal imports
from .display import print_output

print_output("[INFO]","Importing: Graph Functions", delim='', colour='blue')

#
# Functions
#

def show_gradients(palette):
    """
    Visualises the gradients defined in the provided palette dictionary.
    """
    for key in ['cmap_one', 'cmap_two', 'cmap_three', 'cmap_four']:
        if key in palette['figure']:
            fig, ax = plt.subplots(figsize=(6, 1))
            fig.subplots_adjust(bottom=0.5)

            # Create gradient data
            gradient = np.linspace(0, 1, 256).reshape(1, -1)
            ax.imshow(gradient, aspect="auto", cmap=palette['figure'][key])
            ax.set_axis_off()
            plt.show()



def horizontal_bar_graph(data, palette, x_label, y_label, title, **kwargs):
    """
    Creates a horizontal bar graph 
    Parameters:
    - df: pandas DataFrame containing the data
    - graph_palette: Dictionary containing color settings for the graph.
    
    Returns:
    - None: Displays the graph.
    """

    if data.empty:
        print_output("[Warning]", "The provided data for the horizontal bar graph is empty. No graph will be generated.", colour='yellow')
        return

    # Handle kwargs for additional values
    bar_width = kwargs.get('bar_width', 0.7)
    colour_index = kwargs.get('colour_index', 0)
    file_name = kwargs.get('file_name', None)

    # Extract colour pool dynamically and select colour by index (safely wrapped via modulo)
    colour_pool = list(palette['foreground'].values())
    bar_colour = colour_pool[colour_index % len(colour_pool)]

    # Create figure with the palette background
    fig, ax = plt.subplots(figsize=(12, 6), facecolor=palette['figure']['bgcolour'])
    ax.set_facecolor(palette['figure']['bgcolour'])

    # Plot top 20 locations
    data.plot(kind='barh', ax=ax, color=bar_colour, edgecolor='none', width=bar_width)

    # Title and Labels styling
    ax.set_title(title, fontsize=14, fontweight='bold', pad=15, color=palette['figure']['text_colour'])
    ax.set_xlabel(x_label, fontsize=11, labelpad=10, color=palette['figure']['text_colour'])
    ax.set_ylabel(y_label, fontsize=11, labelpad=10, color=palette['figure']['text_colour'])

    # Tick formatting
    ax.tick_params(axis='x', colors=palette['figure']['text_colour'], labelsize=10)
    ax.tick_params(axis='y', colors=palette['figure']['text_colour'], labelsize=10)

    # Spine / Border styling (cleaner look)
    for spine in ['top', 'right']:
        ax.spines[spine].set_visible(False)
    for spine in ['bottom', 'left']:
        ax.spines[spine].set_color(palette['figure']['lines'])
        ax.spines[spine].set_alpha(0.3)

    # Subtle gridlines behind the bars
    ax.grid(axis='x', linestyle='--', alpha=0.15, color=palette['figure']['lines'])
    ax.set_axisbelow(True)

    # Add data labels with comma formatting to the end of each bar
    for p in ax.patches:
        width = p.get_width()
        if width > 0:
            # Position slightly to the right of the bar edge
            ax.text(
                width + (ax.get_xlim()[1] * 0.01), 
                p.get_y() + p.get_height() / 2.0, 
                f"{int(width):,}", 
                va='center', 
                ha='left', 
                color=palette['figure']['text_colour'], 
                fontsize=9,
                fontweight='medium'
            )

    if file_name:
        plt.savefig(file_name, bbox_inches='tight', facecolor=palette['figure']['bgcolour'])

    plt.tight_layout()
    plt.show()




def vertical_bar_graph(data, palette, x_label, y_label, title, **kwargs):
    """
    Creates a vertical bar graph, supporting optional column selection for x-axis labels.
    """

    if data.empty:
        print_output("[Warning]", "The provided data for the vertical bar graph is empty. No graph will be generated.", colour='yellow')
        return

    # Handle kwargs for additional values
    bar_width = kwargs.get('bar_width', 0.7)
    colour_index = kwargs.get('colour_index', 0)
    label_rotation = kwargs.get('label_rotation', 45)
    file_name = kwargs.get('file_name', None)
    x_col = kwargs.get('x_col', None)  # New keyword argument for custom x-axis column
    y_col = kwargs.get('y_col', None)  # Optional specific y-axis column if passing full DataFrame

    # Extract colour pool dynamically and select colour by index (safely wrapped via modulo)
    colour_pool = list(palette['foreground'].values())
    bar_colour = colour_pool[colour_index % len(colour_pool)]

    # Create figure with the palette background
    fig, ax = plt.subplots(figsize=(12, 6), facecolor=palette['figure']['bgcolour'])
    ax.set_facecolor(palette['figure']['bgcolour'])

    # Plot bars based on whether an explicit x_col was specified
    if x_col is not None and y_col is not None:
        x_data = data[x_col]
        y_data = data[y_col]
        ax.bar(x_data, y_data, color=bar_colour, edgecolor='none', width=bar_width)
        # Ensure x-ticks align with category positions if they are strings/categorical
        ax.set_xticks(range(len(x_data)))
        ax.set_xticklabels(x_data)
    elif x_col is not None:
        # If y_col isn't specified, assume the DataFrame index or remaining structure handles it, 
        # or treat the second column as values if data has 2 columns.
        raise ValueError("Please provide both 'x_col' and 'y_col' if plotting directly from a DataFrame column.")
    else:
        # Fallback to default pandas plot behavior using the index
        data.plot(kind='bar', ax=ax, color=bar_colour, edgecolor='none', width=bar_width)

    # Title and Labels styling
    ax.set_title(title, fontsize=14, fontweight='bold', pad=15, color=palette['figure']['text_colour'])
    ax.set_xlabel(x_label, fontsize=11, labelpad=10, color=palette['figure']['text_colour'])
    ax.set_ylabel(y_label, fontsize=11, labelpad=10, color=palette['figure']['text_colour'])

    # Tick formatting (with rotation for categories)
    ax.tick_params(axis='x', colors=palette['figure']['text_colour'], labelsize=10, rotation=label_rotation)
    ax.tick_params(axis='y', colors=palette['figure']['text_colour'], labelsize=10)
    plt.setp(ax.get_xticklabels(), ha='center')  # Center-align x-tick labels

    # Spine / Border styling (cleaner look)
    for spine in ['top', 'right']:
        ax.spines[spine].set_visible(False)
    for spine in ['bottom', 'left']:
        ax.spines[spine].set_color(palette['figure']['lines'])
        ax.spines[spine].set_alpha(0.3)

    # Subtle gridlines behind the bars (horizontal grid for vertical charts)
    ax.grid(axis='y', linestyle='--', alpha=0.15, color=palette['figure']['lines'])
    ax.set_axisbelow(True)

    # Determine if the y-axis values are floating-point or integers
    is_float_data = False
    if y_col is not None and y_col in data.columns:
        is_float_data = np.issubdtype(data[y_col].dtype, np.floating)
    else:
        # Fallback check: see if any bar height has a non-zero decimal part
        is_float_data = any(not float(p.get_height()).is_integer() for p in ax.patches if p.get_height() > 0)

    # Add data labels with dynamic formatting above each bar
    for p in ax.patches:
        height = p.get_height()
        if height > 0:
            # Format dynamically based on whether it's a float or integer
            if is_float_data:
                label_text = f"{height:.2f}"  # Keeps precision clean for floats
            else:
                label_text = f"{int(height):,}"  # Keeps comma separation for large integers

            # Position slightly above the top of the bar
            ax.text(
                p.get_x() + p.get_width() / 2.0, 
                height + (ax.get_ylim()[1] * 0.01), 
                label_text, 
                ha='center', 
                va='bottom', 
                color=palette['figure']['text_colour'], 
                fontsize=9,
                fontweight='medium'
            )
            
    # Expand y-axis slightly to ensure top labels fit comfortably
    ax.set_ylim(0, ax.get_ylim()[1] * 1.12)

    if file_name:
        plt.savefig(file_name, bbox_inches='tight', facecolor=palette['figure']['bgcolour'])

    plt.tight_layout()
    plt.show()
    
    
def vertical_bar_graph_multi(data, palette, x_label, y_label, title, **kwargs):
    """
    Creates a vertical bar graph supporting single or multi-series data.
    """

    if data.empty:
        print_output("[Warning]", "The provided data for the vertical bar graph is empty. No graph will be generated.", colour='yellow')
        return

    # Handle kwargs for additional values
    bar_width = kwargs.get('bar_width', 0.7)
    colour_index = kwargs.get('colour_index', 0)
    label_rotation = kwargs.get('label_rotation', 0)
    value_label_rotation = kwargs.get('value_label_rotation', 0)
    show_value_labels = kwargs.get('show_value_labels', True) # Optional toggle for data labels
    file_name = kwargs.get('file_name', None)
    legend_title = kwargs.get('legend_title', 'Legend')  # Optional legend title for multi-series

    # Extract colour pool dynamically
    colour_pool = list(palette['foreground'].values())

    # Determine colors: Multi-series gets a list of colors, single series gets one color
    if isinstance(data, pd.DataFrame) and data.shape[1] > 1:
        bar_colour = [colour_pool[(colour_index + i) % len(colour_pool)] for i in range(data.shape[1])]
    else:
        bar_colour = colour_pool[colour_index % len(colour_pool)]

    # Create figure with the palette background
    fig, ax = plt.subplots(figsize=(12, 6), facecolor=palette['figure']['bgcolour'])
    ax.set_facecolor(palette['figure']['bgcolour'])

    # Plot vertical bars (pandas handles multi-column grouping automatically)
    data.plot(kind='bar', ax=ax, color=bar_colour, edgecolor='none', width=bar_width)

    # Title and Labels styling
    ax.set_title(title, fontsize=14, fontweight='bold', pad=15, color=palette['figure']['text_colour'])
    ax.set_xlabel(x_label, fontsize=11, labelpad=10, color=palette['figure']['text_colour'])
    ax.set_ylabel(y_label, fontsize=11, labelpad=10, color=palette['figure']['text_colour'])

    # Tick formatting (with rotation for categories)
    ax.tick_params(axis='x', colors=palette['figure']['text_colour'], labelsize=10, rotation=label_rotation)
    ax.tick_params(axis='y', colors=palette['figure']['text_colour'], labelsize=10)
    plt.setp(ax.get_xticklabels(), ha='center')  # Center-align x-tick labels

    # Spine / Border styling (cleaner look)
    for spine in ['top', 'right']:
        ax.spines[spine].set_visible(False)
    for spine in ['bottom', 'left']:
        ax.spines[spine].set_color(palette['figure']['lines'])
        ax.spines[spine].set_alpha(0.3)

    # Subtle gridlines behind the bars
    ax.grid(axis='y', linestyle='--', alpha=0.15, color=palette['figure']['lines'])
    ax.set_axisbelow(True)

    # Style the legend if multiple series are present
    if isinstance(data, pd.DataFrame) and data.shape[1] > 1:
        legend = ax.legend(title=legend_title, frameon=True)
        legend.get_frame().set_facecolor(palette['figure']['bgcolour'])
        legend.get_frame().set_edgecolor(palette['figure']['lines'])
        for text in legend.get_texts():
            text.set_color(palette['figure']['text_colour'])
        if legend.get_title():
            legend.get_title().set_color(palette['figure']['text_colour'])

    if show_value_labels:
        for p in ax.patches:
            height = p.get_height()
            if height > 0:
                ax.text(
                    p.get_x() + p.get_width() / 2.0, 
                    height + (ax.get_ylim()[1] * 0.01), 
                    f"{int(height):,}", 
                    ha='center', 
                    va='bottom', 
                    color=palette['figure']['text_colour'], 
                    fontsize=7,  # Smaller font to prevent crowding
                    fontweight='medium',
                    rotation=value_label_rotation  # Optional: vertical text if bars are tightly packed
                )

    # Expand y-axis slightly to ensure top elements fit comfortably
    ax.set_ylim(0, ax.get_ylim()[1] * 1.12)

    if file_name:
        plt.savefig(file_name, bbox_inches='tight', facecolor=palette['figure']['bgcolour'])

    plt.tight_layout()
    plt.show()



def pie_chart(data, palette, title="", **kwargs):
    """
    Generates a styled pie chart from a pandas Series (e.g., value_counts()).
    Automatically extracts all available colors from the active palette dictionary.
    """

    # Handle empty data case
    if data.empty:
        print_output("[Warning]", "The provided data for the pie chart is empty. No chart will be generated.", colour='yellow')
        return

    # Handle kwargs for additional values
    start_angle = kwargs.get('start_angle', 140)
    file_name = kwargs.get('file_name', None)

    # Extract labels and sizes from the Series
    labels = data.index.tolist()
    sizes = data.values.tolist()

    # Dynamically extract all colour hex codes from the active palette's foreground dictionary
    colour_pool = list(palette['foreground'].values())
    
    # Cycle colours if there are more categories than colours available in the palette
    colours = [colour_pool[i % len(colour_pool)] for i in range(len(sizes))]

    # Create figure
    fig, ax = plt.subplots(figsize=(8, 6), facecolor=palette['figure']['bgcolour'])
    ax.set_facecolor(palette['figure']['bgcolour'])

    wedges, texts, autotexts = ax.pie(
        sizes, 
        labels=labels, 
        autopct='%1.1f%%', 
        startangle=start_angle, 
        colors=colours,
        textprops={'color': palette['figure']['text_colour']}
    )

    # Style text colors for dark or light mode readability
    for text in texts:
        text.set_color(palette['figure']['text_colour'])
        text.set_fontsize(10)
    for autotext in autotexts:
        autotext.set_color(palette['figure']['text_colour'])
        autotext.set_fontsize(9)
        autotext.set_fontweight('bold')

    if title:
        ax.set_title(title, fontsize=14, fontweight='bold', pad=20, color=palette['figure']['text_colour'])

    if file_name:
        plt.savefig(file_name, bbox_inches='tight', facecolor=palette['figure']['bgcolour'])    

    plt.tight_layout()
    plt.show()


def heatmap(data, palette, x_label, y_label, title, **kwargs):
    """
    Generates a heatmap of tweet activity by Day of the Week vs Hour of the Day.
    """

    if data.empty:
        print_output("[Warning]", "The provided data for the heatmap is empty. No heatmap will be generated.", colour='yellow')
        return

    # Handle kwargs for additional values
    cmap_choice = kwargs.get('cmap_choice', palette['figure']['cmap_one'])  # Default to the first colormap in the palette
    file_name = kwargs.get('file_name', None)
    count_label = kwargs.get('count_label', 'Count')  # Optional label for the colorbar

    # Create the Figure 
    fig, ax = plt.subplots(figsize=(14, 6), facecolor=palette['figure']['bgcolour'])
    ax.set_facecolor(palette['figure']['bgcolour'])

    # Draw the heatmap 
    sns.heatmap(
        data, 
        ax=ax, 
        cmap=cmap_choice,              
        cbar_kws={'label': x_label, 'orientation': 'vertical'}, 
        linewidths=0.5, 
        linecolor=palette['figure']['bgcolour']
    )

    # Title and Labels styling
    ax.set_title(title, fontsize=14, fontweight='bold', pad=15, color=palette['figure']['text_colour'])
    ax.set_xlabel(x_label, fontsize=11, labelpad=10, color=palette['figure']['text_colour'])
    ax.set_ylabel(y_label, fontsize=11, labelpad=10, color=palette['figure']['text_colour'])

    # Tick formatting
    ax.tick_params(axis='x', colors=palette['figure']['text_colour'], labelsize=10)
    ax.tick_params(axis='y', colors=palette['figure']['text_colour'], labelsize=10, rotation=0)

    # Colorbar text styling
    cbar = ax.collections[0].colorbar
    cbar.ax.yaxis.set_tick_params(color=palette['figure']['text_colour'])
    plt.setp(cbar.ax.yaxis.get_ticklabels(), color=palette['figure']['text_colour'])
    cbar.set_label(count_label, color=palette['figure']['text_colour'])

    if file_name:
        plt.savefig(file_name, bbox_inches='tight', facecolor=palette['figure']['bgcolour'])

    plt.tight_layout()
    plt.show()




def plot_bubble_chart(data, x_col, y_col, size_col, colour_col, palette, title, x_label, y_label, **kwargs):
    """
    Creates a generalized bubble chart matching the active scientific dark mode aesthetic.
    
    Parameters:
    - data: pandas DataFrame containing the aggregated variables
    - x_col: column name for the x-axis (e.g., 'Launch Year' or 'Hour_of_Day')
    - y_col: column name for the categorical y-axis (e.g., 'Type')
    - size_col: column name controlling bubble sizing
    - colour_col: column name controlling bubble colour mapping
    - palette: Dictionary containing colour settings for the graph
    - title: Graph title
    - x_label: Label for the x-axis
    - y_label: Label for the y-axis
    
    Returns:
    - None: Displays the graph.
    """

    # Handle kwargs for additional values
    cmap_choice = kwargs.get('cmap_choice', palette['figure']['cmap_one'])  
    bubble_scale = kwargs.get('bubble_scale', 0.5)  # Scale factor for bubble sizes
    cbar_label = kwargs.get('cbar_label', 'Count') 
    label_rotation = kwargs.get('label_rotation', 0)
    file_name = kwargs.get('file_name', None)

    # Extract colour properties
    bg_colour = palette['figure']['bgcolour']
    text_colour = palette['figure']['text_colour']
    line_colour = palette['figure']['lines']
    
    # Create figure with the palette background
    fig, ax = plt.subplots(figsize=(14, 8), facecolor=bg_colour)
    ax.set_facecolor(bg_colour)

    # Scatter plot mapping bubbles
    scatter = ax.scatter(
        data[x_col],
        data[y_col],
        s=data[size_col] * bubble_scale,      
        alpha=0.6,
        c=data[colour_col],
        cmap=cmap_choice,          
        edgecolors=line_colour,
        linewidths=0.5
    )

    # Title and Labels styling
    ax.set_title(title, fontsize=14, fontweight='bold', pad=15, color=text_colour)
    ax.set_xlabel(x_label, fontsize=11, labelpad=10, color=text_colour)
    ax.set_ylabel(y_label, fontsize=11, labelpad=10, color=text_colour)

    # Tick formatting
    ax.tick_params(axis='x', colors=text_colour, labelsize=10, rotation=label_rotation)
    ax.tick_params(axis='y', colors=text_colour, labelsize=10)

    # Add padding to y-axis limits if the categorical variable has 3 or fewer unique values to prevent overlap of bubbles with axis labels
    if data[y_col].nunique() <= 3:
        ax.set_ylim(-0.8, len(data[y_col].unique()) - 0.2)

    # Spine styling
    for spine in ax.spines.values():
        spine.set_color(line_colour)
        spine.set_alpha(0.3)

    # Gridlines behind bubbles
    ax.grid(True, color=line_colour, alpha=0.15, linestyle='--')
    ax.set_axisbelow(True)

    # Colorbar styling with matching text colors
    cbar = plt.colorbar(scatter, ax=ax)
    cbar.set_label(cbar_label, color=text_colour, labelpad=10)
    cbar.ax.yaxis.set_tick_params(color=text_colour)
    plt.setp(cbar.ax.get_yticklabels(), color=text_colour)

    if file_name:
        plt.savefig(file_name, bbox_inches='tight', facecolor=bg_colour)

    plt.tight_layout()
    plt.show()



def line_graph_multi(data, palette, x_label, y_label, title, **kwargs):
  """Creates a line graph supporting single or multi-series data,

  matching the project's custom visual style.
  """
  if isinstance(data, pd.DataFrame) and data.empty:
    print_output(
        "[Warning]",
        "The provided data for the line graph is empty. No graph will be"
        " generated.",
        colour="yellow",
    )
    return
  elif isinstance(data, pd.Series) and data.empty:
    print_output(
        "[Warning]",
        "The provided data for the line graph is empty. No graph will be"
        " generated.",
        colour="yellow",
    )
    return

  # Handle kwargs for custom configuration
  linewidth = kwargs.get("linewidth", 2)
  marker = kwargs.get("marker", "o")
  colour_index = kwargs.get("colour_index", 0)
  label_rotation = kwargs.get("label_rotation", 0)
  file_name = kwargs.get("file_name", None)

  colour_pool = list(palette["foreground"].values())

  # Determine colors for single vs multi-series
  if isinstance(data, pd.DataFrame) and data.shape[1] > 1:
    line_colours = [
        colour_pool[(colour_index + i) % len(colour_pool)]
        for i in range(data.shape[1])
    ]
  else:
    line_colours = colour_pool[colour_index % len(colour_pool)]

  # Create figure with the palette background
  fig, ax = plt.subplots(
      figsize=(12, 6), facecolor=palette["figure"]["bgcolour"]
  )
  ax.set_facecolor(palette["figure"]["bgcolour"])

  # Plot lines
  if isinstance(data, pd.DataFrame):
    data.plot(
        kind="line",
        ax=ax,
        color=line_colours,
        linewidth=linewidth,
        marker=marker,
    )
  else:
    ax.plot(
        data.index,
        data.values,
        color=line_colours,
        linewidth=linewidth,
        marker=marker,
    )

  # Title and Labels styling
  ax.set_title(
      title,
      fontsize=14,
      fontweight="bold",
      pad=15,
      color=palette["figure"]["text_colour"],
  )
  ax.set_xlabel(
      x_label, fontsize=11, labelpad=10, color=palette["figure"]["text_colour"]
  )
  ax.set_ylabel(
      y_label, fontsize=11, labelpad=10, color=palette["figure"]["text_colour"]
  )

  # Tick formatting
  ax.tick_params(
      axis="x",
      colors=palette["figure"]["text_colour"],
      labelsize=10,
      rotation=label_rotation,
  )
  ax.tick_params(
      axis="y", colors=palette["figure"]["text_colour"], labelsize=10
  )

  # Spine / Border styling
  for spine in ["top", "right"]:
    ax.spines[spine].set_visible(False)
  for spine in ["bottom", "left"]:
    ax.spines[spine].set_color(palette["figure"]["lines"])
    ax.spines[spine].set_alpha(0.3)

  # Subtle gridlines
  ax.grid(
      axis="both", linestyle="--", alpha=0.15, color=palette["figure"]["lines"]
  )
  ax.set_axisbelow(True)

  # Legend styling for multi-series
  if isinstance(data, pd.DataFrame) and data.shape[1] > 1:
    legend = ax.legend(frameon=True)
    legend.get_frame().set_facecolor(palette["figure"]["bgcolour"])
    legend.get_frame().set_edgecolor(palette["figure"]["lines"])
    for text in legend.get_texts():
      text.set_color(palette["figure"]["text_colour"])

  if file_name:
    plt.savefig(
        file_name, bbox_inches="tight", facecolor=palette["figure"]["bgcolour"]
    )

  plt.tight_layout()
  plt.show()

def scatter_graph(x, y, palette, x_label, y_label, title, **kwargs):
  """Creates a scatter plot matching the project's custom visual style,
  supporting discrete multi-class colour mapping from the categorical colour pool.
  """
  if len(x) == 0 or len(y) == 0:
    print_output(
        "[Warning]",
        "The provided data for the scatter graph is empty. No graph will be"
        " generated.",
        colour="yellow",
    )
    return

  # Handle kwargs
  s = kwargs.get("s", 30)
  alpha = kwargs.get("alpha", 0.7)
  zorder = kwargs.get("zorder", 2)
  colour_index = kwargs.get("colour_index", 0)
  label_rotation = kwargs.get("label_rotation", 0)
  file_name = kwargs.get("file_name", None)
  c = kwargs.get("c", None)  # Optional sequence of cluster IDs or category labels
  legend_title = kwargs.get("legend_title", "Clusters")

  # Create figure with the palette background
  fig, ax = plt.subplots(
      figsize=(12, 6), facecolor=palette["figure"]["bgcolour"]
  )
  ax.set_facecolor(palette["figure"]["bgcolour"])

  # Extract colour pool list
  colour_pool = list(palette["categorical"].values())

  # Determine if plotting discrete categories or a single color
  if c is not None:
    import numpy as np

    x_arr = np.asarray(x)
    y_arr = np.asarray(y)
    c_arr = np.asarray(c, dtype=object)
    unique_categories = np.unique(c_arr)

    # Plot each category separately so we can assign distinct palette colors & legend labels
    for i, cat_val in enumerate(unique_categories):
      mask = c_arr == cat_val
      cat_color = colour_pool[i % len(colour_pool)]
      ax.scatter(
          x_arr[mask],
          y_arr[mask],
          color=cat_color,
          s=s,
          alpha=alpha,
          edgecolors="none",
          label=str(cat_val),
          zorder=zorder,
      )

    # Style the legend for discrete categories
    legend = ax.legend(frameon=True, title=legend_title)
    legend.get_frame().set_facecolor(palette["figure"]["bgcolour"])
    legend.get_frame().set_edgecolor(palette["figure"]["lines"])

    # Make legend markers full opacity even when scatter points use low alpha
    handles = getattr(legend, "legend_handles", None) or getattr(
        legend, "legendHandles", []
    )
    for handle in handles:
      handle.set_alpha(1.0)

    for text in legend.get_texts():
      text.set_color(palette["figure"]["text_colour"])
    if legend.get_title():
      legend.get_title().set_color(palette["figure"]["text_colour"])
  else:
    scatter_colour = colour_pool[colour_index % len(colour_pool)]
    ax.scatter(x, y, color=scatter_colour, s=s, alpha=alpha, edgecolors="none")

  # Title and Labels styling
  ax.set_title(
      title,
      fontsize=14,
      fontweight="bold",
      pad=15,
      color=palette["figure"]["text_colour"],
  )
  ax.set_xlabel(
      x_label, fontsize=11, labelpad=10, color=palette["figure"]["text_colour"]
  )
  ax.set_ylabel(
      y_label, fontsize=11, labelpad=10, color=palette["figure"]["text_colour"]
  )

  # Tick formatting
  ax.tick_params(
      axis="x",
      colors=palette["figure"]["text_colour"],
      labelsize=10,
      rotation=label_rotation,
  )
  ax.tick_params(
      axis="y", colors=palette["figure"]["text_colour"], labelsize=10
  )

  # Spine / Border styling
  for spine in ["top", "right"]:
    ax.spines[spine].set_visible(False)
  for spine in ["bottom", "left"]:
    ax.spines[spine].set_color(palette["figure"]["lines"])
    ax.spines[spine].set_alpha(0.3)

  # Subtle gridlines
  ax.grid(
      axis="both", linestyle="--", alpha=0.15, color=palette["figure"]["lines"]
  )
  ax.set_axisbelow(True)

  if file_name:
    plt.savefig(
        file_name, bbox_inches="tight", facecolor=palette["figure"]["bgcolour"]
    )

  plt.tight_layout()
  plt.show()



def box_plot(data, x_col, y_col, palette, x_label, y_label, title, **kwargs):
    """
    Creates a styled box plot matching the project's custom visual aesthetic,
    supporting category comparison with dynamic foreground color mapping.
    """
    if data.empty:
        print_output("[Warning]", "The provided data for the box plot is empty. No graph will be generated.", colour='yellow')
        return

    # Handle kwargs for additional values
    colour_index = kwargs.get('colour_index', 0)
    label_rotation = kwargs.get('label_rotation', 0)
    show_fliers = kwargs.get('show_fliers', True)
    fliersize = kwargs.get('fliersize', 2)
    linewidth = kwargs.get('linewidth', 1.5)
    box_width = kwargs.get('box_width', 0.5)
    file_name = kwargs.get('file_name', None)

    # Extract colour pool dynamically and map across unique categories
    colour_pool = list(palette['foreground'].values())
    num_categories = data[x_col].nunique()
    box_colours = [colour_pool[(colour_index + i) % len(colour_pool)] for i in range(num_categories)]

    # Create figure with the palette background
    fig, ax = plt.subplots(figsize=(12, 6), facecolor=palette['figure']['bgcolour'])
    ax.set_facecolor(palette['figure']['bgcolour'])

    # Draw the box plot
    sns.boxplot(
        data=data,
        x=x_col,
        y=y_col,
        hue=x_col,
        palette=box_colours,
        legend=False,
        ax=ax,
        width=box_width,
        linewidth=linewidth,
        showfliers=show_fliers,
        fliersize=fliersize,
        boxprops=dict(edgecolor=palette['figure']['text_colour']),
        medianprops=dict(color=palette['figure']['text_colour'], linewidth=2),
        whiskerprops=dict(color=palette['figure']['text_colour']),
        capprops=dict(color=palette['figure']['text_colour']),
        flierprops=dict(marker='o', markerfacecolor=palette['figure']['text_colour'], alpha=0.4, markeredgecolor='none')
    )

    # Title and Labels styling
    ax.set_title(title, fontsize=14, fontweight='bold', pad=15, color=palette['figure']['text_colour'])
    ax.set_xlabel(x_label, fontsize=11, labelpad=10, color=palette['figure']['text_colour'])
    ax.set_ylabel(y_label, fontsize=11, labelpad=10, color=palette['figure']['text_colour'])

    # Tick formatting
    ax.tick_params(axis='x', colors=palette['figure']['text_colour'], labelsize=10, rotation=label_rotation)
    ax.tick_params(axis='y', colors=palette['figure']['text_colour'], labelsize=10)

    # Spine / Border styling (cleaner look)
    for spine in ['top', 'right']:
        ax.spines[spine].set_visible(False)
    for spine in ['bottom', 'left']:
        ax.spines[spine].set_color(palette['figure']['lines'])
        ax.spines[spine].set_alpha(0.3)

    # Subtle horizontal gridlines behind the boxes
    ax.grid(axis='y', linestyle='--', alpha=0.15, color=palette['figure']['lines'])
    ax.set_axisbelow(True)

    if file_name:
        plt.savefig(file_name, bbox_inches='tight', facecolor=palette['figure']['bgcolour'])

    plt.tight_layout()
    plt.show()

