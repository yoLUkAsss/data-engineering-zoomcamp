import pandas as pd
import click


@click.command()
@click.option('--input_file', required=True, help='Path to the input parquet file')
@click.option('--output_file', required=True, help='Path to the output CSV file')
def convert_parquet_to_csv(input_file, output_file):
    """Convert a parquet file to CSV format."""
    try:
        click.echo(f"Reading parquet file: {input_file}")
        df = pd.read_parquet(input_file)
        
        click.echo(f"Converting to CSV and saving to: {output_file}")
        df.to_csv(output_file, index=False)
        
        click.echo(f"✓ Successfully converted {input_file} to {output_file}")
        click.echo(f"  Total rows: {len(df)}")
        click.echo(f"  Total columns: {len(df.columns)}")
    except Exception as e:
        click.echo(f"✗ Error: {str(e)}", err=True)
        raise


if __name__ == "__main__":
    convert_parquet_to_csv()
